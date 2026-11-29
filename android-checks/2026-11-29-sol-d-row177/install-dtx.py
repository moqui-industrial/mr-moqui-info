"""Load the worktree's exact withDtx method in both row 177 fixture pages."""
import hashlib
from pathlib import Path
import sys

from android_screen_receiver import Page

import json
from urllib.request import urlopen

source = Path(sys.argv[1]).read_text()
start = source.index('        withDtx(sdp) {')
end = source.index('\n        },', start) + len('\n        },')
method = source[start:end]
for port, origin in [(9360, 'http://moqui-shell.localhost'), (9362, 'http://localhost:18160')]:
    with urlopen(f'http://127.0.0.1:{port}/json/list', timeout=5) as response:
        target = next(p for p in json.load(response) if p['type'] == 'page' and p['url'].startswith(origin + '/'))
    page = Page(target['webSocketDebuggerUrl'])
    try:
        result = page.evaluate(f"moqui.call.withDtx = ({{{method}}}).withDtx; moqui.call.withDtx.toString()")
        if result.strip() != method.strip().removesuffix(','):
            raise RuntimeError(f'The loaded method differs from the worktree for {origin}')
        print(f'{origin} method sha256 {hashlib.sha256(method.encode()).hexdigest()}')
    finally:
        page.close()
