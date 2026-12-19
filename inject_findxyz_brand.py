#!/usr/bin/env python3
"""Inject FindXYZ shared header/brand snippet into an HTML file (idempotent)."""
import re, sys
from pathlib import Path
target = Path(sys.argv[1])
snippet = Path(__file__).with_name("findxyz-brand-header.html").read_text(encoding="utf-8")
html = target.read_text(encoding="utf-8")
if "FindXYZ shared header + brand" in html:
    print("already injected:", target); raise SystemExit(0)
link = re.search(r'<link rel="icon"[^>]*>\n', snippet)
if link:
    snippet = snippet.replace(link.group(0), "")
    html = re.sub(r"</head>", link.group(0) + "</head>", html, count=1, flags=re.I)
html, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + snippet, html, count=1, flags=re.I)
if n == 0:
    raise SystemExit("no <body> tag found in " + str(target))
target.write_text(html, encoding="utf-8")
print("injected FindXYZ header into", target)
