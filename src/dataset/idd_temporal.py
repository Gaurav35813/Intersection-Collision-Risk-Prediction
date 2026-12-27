"""Read-only manifest access for IDD Temporal image ZIP archives.

This module indexes archive paths only. It does not extract or decode images,
and it makes no claim that consecutive names represent continuous video.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import PurePosixPath
import re
import zipfile
from typing import Iterable
from io import BytesIO

from PIL import Image, UnidentifiedImageError


_GROUP_RE = re.compile(r"\d{5}")
_SEQUENCE_RE = re.compile(r"(?P<sequence_id>\d+)_leftImg8bit")
_FRAME_RE = re.compile(r"(?P<frame_id>\d+)\.jpeg", re.IGNORECASE)
_ANCHOR_RE = re.compile(r"(?P<sequence_id>\d+)_leftImg8bit\.jpeg", re.IGNORECASE)


@dataclass(frozen=True)
class FrameRecord:
    """One image path and its filename-derived identifiers."""

    sequence_id: str
    group_id: str
    frame_id: int | None
    archive_path: str
    is_sequence_anchor: bool = False


def parse_image_path(archive_path: str) -> FrameRecord | None:
    """Parse a supported IDD Temporal ZIP image path, else return ``None``.

    Numeric ``<frame>.jpeg`` files have integer frame IDs. The special
    ``<sequence-id>_leftImg8bit.jpeg`` file is retained with ``frame_id=None``
    because its temporal position is not established by the filename schema.
    """
    path = PurePosixPath(archive_path)
    parts = path.parts
    if len(parts) != 4 or parts[0] != "idd_temporal_test_2":
        return None
    group_id, sequence_dir, filename = parts[1:]
    if not _GROUP_RE.fullmatch(group_id):
        return None
    sequence_match = _SEQUENCE_RE.fullmatch(sequence_dir)
    if not sequence_match:
        return None
    sequence_id = sequence_match.group("sequence_id")
    anchor_match = _ANCHOR_RE.fullmatch(filename)
    if anchor_match and anchor_match.group("sequence_id") == sequence_id:
        return FrameRecord(sequence_id, group_id, None, archive_path, True)
    frame_match = _FRAME_RE.fullmatch(filename)
    if frame_match:
        return FrameRecord(sequence_id, group_id, int(frame_match.group("frame_id")), archive_path)
    return None


def order_sequence_records(records: Iterable[FrameRecord]) -> list[FrameRecord]:
    """Order numeric frames ascending, followed by anchor records.

    Anchor placement is a deterministic manifest convention only; it does not
    assert that the anchor image occurs before or after numeric frames.
    """
    return sorted(records, key=lambda record: (record.is_sequence_anchor, record.frame_id or -1, record.archive_path))


def build_manifest(zip_path: str) -> list[FrameRecord]:
    """Build a deterministic manifest from supported image paths in a ZIP."""
    records: list[FrameRecord] = []
    with zipfile.ZipFile(zip_path) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            record = parse_image_path(info.filename)
            if record is not None:
                records.append(record)
    return sorted(records, key=lambda r: (r.group_id, r.sequence_id, r.is_sequence_anchor, r.frame_id or -1, r.archive_path))


def iter_sequence_frames(zip_path: str, group_id: str | None = None, sequence_id: str | None = None):
    """Yield ``(record, RGB PIL image)`` from selected ZIP sequences in memory.

    Records are ordered by group, sequence, numeric frame ID, then the
    explicitly marked anchor. Consumers must reset temporal state when the
    ``(group_id, sequence_id)`` pair changes. Image bytes are read from the
    archive and never extracted to disk.
    """
    manifest = build_manifest(zip_path)
    selected = [
        record for record in manifest
        if (group_id is None or record.group_id == group_id)
        and (sequence_id is None or record.sequence_id == sequence_id)
    ]
    with zipfile.ZipFile(zip_path) as archive:
        for record in selected:
            try:
                with Image.open(BytesIO(archive.read(record.archive_path))) as image:
                    image.load()
                    yield record, image.convert("RGB")
            except (KeyError, OSError, UnidentifiedImageError) as exc:
                raise ValueError(f"Could not decode ZIP image: {record.archive_path}") from exc
