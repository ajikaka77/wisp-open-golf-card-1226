#!/usr/bin/env python3
"""Entrypoint: writes the golf card to /output/entry.png.

Re-renders card.png deterministically via card.py when Pillow is available;
otherwise decodes the embedded base64 snapshot in card.b64.
"""

import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _card_bytes():
    try:
        sys.path.insert(0, HERE)
        from io import BytesIO

        import card

        buf = BytesIO()
        card.render().quantize(256, method=card.Image.Quantize.FASTOCTREE).save(
            buf, "PNG", optimize=True)
        return buf.getvalue()
    except Exception:
        with open(os.path.join(HERE, "card.b64")) as fh:
            return base64.b64decode(fh.read())


def main():
    data = _card_bytes()
    if os.access(HERE, os.W_OK):
        try:
            with open(os.path.join(HERE, "card.png"), "wb") as fh:
                fh.write(data)
        except OSError:
            pass
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        if os.path.isdir(out) and os.access(out, os.W_OK):
            with open(os.path.join(out, "entry.png"), "wb") as fh:
                fh.write(data)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
