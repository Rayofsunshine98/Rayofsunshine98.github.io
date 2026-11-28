"""Checks for tools/prepare_photo.py."""
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageCms

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from prepare_photo import prepare  # noqa: E402

GPS_IFD = 0x8825
ORIENTATION = 0x0112
DISPLAY_P3 = Path("/System/Library/ColorSync/Profiles/Display P3.icc")


class PreparePhoto(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def make_phone_photo(self):
        src = self.dir / "phone.jpg"
        exif = Image.Exif()
        exif[ORIENTATION] = 6
        exif[GPS_IFD] = {1: "N", 2: (53.0, 32.0, 0.0)}
        Image.new("RGB", (4000, 2000), "gray").save(
            src, exif=exif, xmp=b"<x:xmpmeta>place</x:xmpmeta>", comment=b"home")
        self.assertIn(GPS_IFD, Image.open(src).getexif())
        return src

    def test_prepare_rotates_strips_and_resizes(self):
        dest = self.dir / "out.jpg"
        prepare(self.make_phone_photo(), dest)
        out = Image.open(dest)
        self.assertEqual(out.size, (800, 1600))
        self.assertEqual(dict(out.getexif()), {})
        self.assertNotIn("xmp", out.info)
        self.assertNotIn("comment", out.info)

    def test_prepare_accepts_a_200_megapixel_class_photo(self):
        src, dest = self.dir / "huge.jpg", self.dir / "huge-out.jpg"
        Image.new("L", (14000, 13000), 128).save(src)
        prepare(src, dest)
        self.assertEqual(Image.open(dest).size, (1600, 1486))

    def test_prepare_does_not_enlarge(self):
        src, dest = self.dir / "small.png", self.dir / "small.jpg"
        Image.new("RGBA", (300, 200), "gray").save(src)
        prepare(src, dest)
        self.assertEqual(Image.open(dest).size, (300, 200))

    def test_prepare_refuses_to_overwrite_source(self):
        src = self.make_phone_photo()
        before = src.read_bytes()
        with self.assertRaises(ValueError):
            prepare(src, self.dir / "." / "phone.jpg")
        self.assertEqual(src.read_bytes(), before)


    @unittest.skipUnless(DISPLAY_P3.is_file(), "needs the macOS Display P3 profile")
    def test_prepare_converts_wide_gamut_colour_to_srgb(self):
        src, dest = self.dir / "p3.png", self.dir / "p3-out.png"
        Image.new("RGB", (10, 10), (200, 100, 50)).save(
            src, icc_profile=DISPLAY_P3.read_bytes())
        expected = ImageCms.profileToProfile(
            Image.open(src), str(DISPLAY_P3), ImageCms.createProfile("sRGB"))
        prepare(src, dest)
        out = Image.open(dest)
        self.assertNotEqual(expected.getpixel((0, 0)), (200, 100, 50))
        self.assertEqual(out.getpixel((0, 0)), expected.getpixel((0, 0)))
        self.assertNotIn("icc_profile", out.info)


if __name__ == "__main__":
    unittest.main()
