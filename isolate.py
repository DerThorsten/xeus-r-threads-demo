"""Make the built site cross-origin isolated on a host that cannot send headers.

Threads need shared memory, which a browser only gives to a cross-origin
isolated page (COOP / COEP headers). GitHub Pages cannot send them, so the
service worker of https://github.com/gzuidhof/coi-serviceworker adds them:
this script loads it first in every page of the site.
"""

import sys
from pathlib import Path

site = Path(sys.argv[1])
worker = Path(__file__).parent / "coi-serviceworker.min.js"
(site / worker.name).write_bytes(worker.read_bytes())

for page in site.rglob("index.html"):
    up = "../" * (len(page.relative_to(site).parts) - 1)
    tag = f'<script src="{up}{worker.name}"></script>'
    html = page.read_text()
    if tag not in html:
        page.write_text(html.replace("<head>", "<head>\n" + tag, 1))
        print("isolated", page)
