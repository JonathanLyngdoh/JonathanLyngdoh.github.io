#!/usr/bin/env python3
"""Local preview server with a correct WebP MIME type.

On some systems (notably Windows), ``python -m http.server`` resolves
``.webp`` to ``application/octet-stream``. Browsers then download the file
instead of displaying it when the WorkTrack screenshot is opened in a new tab.

This script uses only the Python standard library and overrides that one
mapping, so the full-size screenshot opens in the browser as an image.

Usage:
    python serve.py [port]

Then open http://127.0.0.1:<port>/ (default port: 8000).
"""

import functools
import http.server
import sys

DEFAULT_PORT = 8000


class PortfolioRequestHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".webp": "image/webp",
    }


def main() -> None:
    try:
        port = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PORT
    except ValueError:
        print(f"Invalid port: {sys.argv[1]}")
        raise SystemExit(2)

    handler = functools.partial(PortfolioRequestHandler, directory=".")
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Portfolio preview: http://127.0.0.1:{port}/")
        print("Press Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
