#!/usr/bin/env python3
"""Builds README.md from data/sections.json and data/tools.json. Run: python3 scripts/build.py"""
import json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
groups = json.loads((root / "data/sections.json").read_text())
tools = json.loads((root / "data/tools.json").read_text())

ids = {s["id"] for g in groups for s in g["sections"]}
errors, seen = [], {}
for t in tools:
    where = t.get("name", "?")
    if set(t) != {"section", "name", "url", "description"}:
        errors.append(f"{where}: needs exactly section, name, url, description")
        continue
    if t["section"] not in ids:
        errors.append(f"{where}: unknown section {t['section']}")
    if not re.match(r"https?://\S+$", t["url"]):
        errors.append(f"{where}: bad url")
    if t["description"].endswith(".") or not 2 <= len(t["description"].split()) <= 16:
        errors.append(f"{where}: description must be 2-16 words with no final period")
    key = re.sub(r"^https?://(www\.)?", "", t["url"].lower()).rstrip("/")
    if key in seen:
        errors.append(f"{where}: same url as {seen[key]}")
    seen[key] = where
if errors:
    sys.exit("\n".join(errors))

anchor = lambda s: re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")
by = {}
for t in tools:
    by.setdefault(t["section"], []).append(t)

out = [
    "# Awesome Trading Tools [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
    "",
    f"A curated list of {len(tools):,} tools for traders, investors and quants: platforms, data services and open-source libraries, grouped by what they do.",
    "",
    "## Contents",
    "",
]
body = []
for g in groups:
    secs = [s for s in g["sections"] if by.get(s["id"])]
    if not secs:
        continue
    out.append(f"- [{g['group']}](#{anchor(g['group'])})")
    body += [f"## {g['group']}", "", g["about"], ""]
    for s in secs:
        out.append(f"  - [{s['title']}](#{anchor(s['title'])})")
        body += [f"### {s['title']}", ""]
        body += [f"- [{t['name']}]({t['url']}) - {t['description']}." for t in sorted(by[s["id"]], key=lambda t: t["name"].lower())]
        body.append("")
out += ["- [Contributing](#contributing)", "- [Disclosure](#disclosure)", ""] + body + [
    "## Contributing",
    "",
    "Know a tool that belongs here, or see an entry that is wrong? [Open an issue](../../issues/new/choose) or send a pull request. The rules are in [CONTRIBUTING.md](CONTRIBUTING.md).",
    "",
    "## Disclosure",
    "",
    "Every link in this list goes straight to the tool's own website or repository. None of them is an affiliate link. A tool cannot pay to be listed here.",
    "",
    "Nothing here is investment advice.",
    "",
    "## License",
    "",
    "[CC0 1.0](LICENSE). The list is in the public domain.",
    "",
]
titles = [anchor(l[l.index(" ") + 1:]) for l in out if l.startswith(("## ", "### "))]
dup = {a for a in titles if titles.count(a) > 1}
if dup:
    sys.exit(f"duplicate headings: {dup}")
(root / "README.md").write_text("\n".join(out))
print(f"README.md: {len(tools)} tools in {sum(1 for l in out if l.startswith('### '))} sections")
