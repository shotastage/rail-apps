#!/usr/bin/env python3
"""Generate and verify the static site for Cloudflare Workers."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OPTIONS = (
    '--base', '',
    '--origin', 'https://rail-apps.mgq.app',
    '--output', '.cloudflare-dist',
)

subprocess.run(
    [sys.executable, 'tools/build.py', *OPTIONS, '--hosting', 'cloudflare'],
    cwd=ROOT,
    check=True,
)
subprocess.run([sys.executable, 'tools/check.py', *OPTIONS], cwd=ROOT, check=True)
