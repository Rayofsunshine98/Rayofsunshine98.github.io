#!/usr/bin/env python3
"""Make a photo safe and small enough for the website.

Usage: python3 tools/prepare_photo.py SRC DEST

Turns the photo upright, shrinks it to at most 1600 px on the long side and
saves the pixels only, so location, camera and other metadata are left behind.
Needs Pillow. For iPhone .heic files, first convert them with:
    sips -s format jpeg photo.heic --out photo.jpg
"""
import io
import sys
from pathlib import Path

from PIL import Image, ImageCms, ImageOps

# These are the owner's own photos; allow the largest phone cameras (200 MP).
Image.MAX_IMAGE_PIXELS = 300_000_000


def prepare(src: Path, dest: Path, max_px: int = 1600) -> None:
    """Write an upright, resized, metadata-free copy of `src` to `dest`."""
    src, dest = Path(src), Path(dest)
    if dest.resolve() == src.resolve() or (dest.exists() and dest.samefile(src)):
        raise ValueError("DEST must be a different file from SRC")
    with Image.open(src) as original:
        profile = original.info.get("icc_profile")
        image = ImageOps.exif_transpose(original)
        if profile:
            image = ImageCms.profileToProfile(
                image, ImageCms.ImageCmsProfile(io.BytesIO(profile)),
                ImageCms.createProfile("sRGB"), outputMode="RGB")
        else:
            image = image.convert("RGB")
    image.thumbnail((max_px, max_px))
    clean = Image.new("RGB", image.size)
    clean.paste(image)
    dest.parent.mkdir(parents=True, exist_ok=True)
    clean.save(dest, quality=85)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    prepare(Path(sys.argv[1]), Path(sys.argv[2]))
    print(f"Saved {sys.argv[2]}")
