#!/usr/bin/env python3
# The bundled download_from_google_storage.py and its subprocess2/gsutil
# dependencies are Python 2 only. This shim delegates to the Python 3
# implementation from the modern depot_tools checkout that the build
# environment provides (override location with PY3_DOWNLOAD_FROM_GS).

import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
candidates = [
    os.environ.get('PY3_DOWNLOAD_FROM_GS'),
    os.path.join(here, os.pardir, os.pardir, 'secondary_disk',
                 'depot_tools', 'download_from_google_storage.py'),
    os.path.join(here, os.pardir, os.pardir, os.pardir, 'depot_tools',
                 'download_from_google_storage.py'),
]
for candidate in candidates:
    if candidate and os.path.isfile(candidate):
        os.execv(sys.executable, [sys.executable, candidate] + sys.argv[1:])

sys.stderr.write(
    'download_from_google_storage: no Python 3 implementation found; '
    'set PY3_DOWNLOAD_FROM_GS to the py3 copy of the script.\n')
sys.exit(1)
