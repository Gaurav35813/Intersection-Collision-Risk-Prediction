import unittest
import zipfile
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from src.dataset.idd_temporal import build_manifest, iter_sequence_frames, order_sequence_records, parse_image_path


class IDDTemporalManifestTests(unittest.TestCase):
    def test_parses_numeric_frame(self):
        record = parse_image_path("idd_temporal_test_2/00134/244765_leftImg8bit/0001790.jpeg")
        self.assertIsNotNone(record)
        self.assertEqual((record.group_id, record.sequence_id, record.frame_id), ("00134", "244765", 1790))
        self.assertFalse(record.is_sequence_anchor)

    def test_parses_anchor_without_inventing_frame_position(self):
        record = parse_image_path("idd_temporal_test_2/00134/244765_leftImg8bit/244765_leftImg8bit.jpeg")
        self.assertIsNotNone(record)
        self.assertIsNone(record.frame_id)
        self.assertTrue(record.is_sequence_anchor)

    def test_rejects_unrecognized_layout(self):
        self.assertIsNone(parse_image_path("idd_temporal_test_2/00134/244765_leftImg8bit/labels.json"))
        self.assertIsNone(parse_image_path("other/00134/244765_leftImg8bit/0001.jpeg"))

    def test_orders_numeric_frames_and_keeps_anchor_explicit(self):
        paths = [
            "idd_temporal_test_2/00134/244765_leftImg8bit/0003.jpeg",
            "idd_temporal_test_2/00134/244765_leftImg8bit/244765_leftImg8bit.jpeg",
            "idd_temporal_test_2/00134/244765_leftImg8bit/0001.jpeg",
        ]
        ordered = order_sequence_records([parse_image_path(path) for path in paths])
        self.assertEqual([r.frame_id for r in ordered], [1, 3, None])
        self.assertTrue(ordered[-1].is_sequence_anchor)

    def test_builds_manifest_from_zip_paths_without_extracting(self):
        with TemporaryDirectory() as temp_dir:
            zip_path = Path(temp_dir) / "small.zip"
            with zipfile.ZipFile(zip_path, "w") as archive:
                for name in (
                    "idd_temporal_test_2/00134/244765_leftImg8bit/0002.jpeg",
                    "idd_temporal_test_2/00134/244765_leftImg8bit/244765_leftImg8bit.jpeg",
                    "idd_temporal_test_2/00134/244765_leftImg8bit/0001.jpeg",
                    "idd_temporal_test_2/00134/244765_leftImg8bit/labels.json",
                ):
                    archive.writestr(name, b"placeholder")
            manifest = build_manifest(str(zip_path))
            self.assertEqual([r.frame_id for r in manifest], [1, 2, None])
            self.assertEqual(len(list(Path(temp_dir).iterdir())), 1)

    def test_reads_selected_frames_in_memory_and_orders_sequence(self):
        with TemporaryDirectory() as temp_dir:
            zip_path = Path(temp_dir) / "images.zip"
            buffer = BytesIO()
            Image.new("RGB", (8, 6), "red").save(buffer, format="JPEG")
            image_bytes = buffer.getvalue()
            names = [
                "idd_temporal_test_2/00134/244765_leftImg8bit/0002.jpeg",
                "idd_temporal_test_2/00134/244765_leftImg8bit/0001.jpeg",
                "idd_temporal_test_2/00134/244765_leftImg8bit/244765_leftImg8bit.jpeg",
            ]
            with zipfile.ZipFile(zip_path, "w") as archive:
                for name in names:
                    archive.writestr(name, image_bytes)
            frames = list(iter_sequence_frames(str(zip_path), "00134", "244765"))
            self.assertEqual([r.frame_id for r, _ in frames], [1, 2, None])
            self.assertTrue(all(image.size == (8, 6) for _, image in frames))

    def test_invalid_image_raises_clear_error(self):
        with TemporaryDirectory() as temp_dir:
            zip_path = Path(temp_dir) / "bad.zip"
            with zipfile.ZipFile(zip_path, "w") as archive:
                archive.writestr("idd_temporal_test_2/00134/244765_leftImg8bit/0001.jpeg", b"bad")
            with self.assertRaisesRegex(ValueError, "Could not decode ZIP image"):
                list(iter_sequence_frames(str(zip_path)))


if __name__ == "__main__":
    unittest.main()
