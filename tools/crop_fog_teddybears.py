#!/usr/bin/env python3
"""Recreate the teddy icons from the original screenshots. Requires Pillow."""

import json
from pathlib import Path

from PIL import Image


def main():
    root = Path(__file__).resolve().parent.parent
    output = root / 'icons' / 'fog-teddybears'
    manifest = json.loads((output / 'sources.json').read_text())
    sources = root / manifest['sourceDirectory']
    crop = tuple(manifest['crop'])
    expected_size = tuple(manifest['sourceSize'])
    ids = [item['id'] for item in manifest['items']]
    if len(ids) != len(set(ids)):
        raise ValueError('Each source must have a unique achievement ID.')

    # Check every source before writing any output.
    for item in manifest['items']:
        with Image.open(sources / item['source']) as image:
            if image.size != expected_size:
                raise ValueError(f"Unexpected screenshot size: {item['source']}")
    if not (0 <= crop[0] < crop[2] <= expected_size[0] and
            0 <= crop[1] < crop[3] <= expected_size[1]):
        raise ValueError('The crop must fit inside the screenshots.')

    for item in manifest['items']:
        with Image.open(sources / item['source']) as image:
            image.crop(crop).save(output / f"{item['id']}.png", optimize=True)
    print(f"Cropped {len(ids)} teddy icons into {output}")


if __name__ == '__main__':
    main()
