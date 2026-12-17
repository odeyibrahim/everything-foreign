#!/usr/bin/env python3
"""Preview the site locally: python3 tools/serve.py  ->  http://localhost:8000 (no npm needed).
Note: Netlify Forms do not run locally; test submissions on the deployed site with tools/check.py."""
import http.server, os, functools
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
print("Serving http://localhost:8000  (Ctrl+C to stop)")
http.server.ThreadingHTTPServer(("", 8000), h).serve_forever()
