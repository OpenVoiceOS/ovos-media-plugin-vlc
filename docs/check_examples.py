#!/usr/bin/env python3
"""Compare the tables and JSON blocks of the docs with the source files.

The script reads the source as text and as an AST. It imports no package of
this repository. It exits 1 on a difference.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
errors = []


def same(label, documented, source):
    if documented != source:
        errors.append(f"{label}: docs {documented!r}, source {source!r}")
    else:
        print(f"ok  {label}: {len(source)} item(s)")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def tables(path):
    """Each markdown table of a page: (header cells, rows of cells)."""
    found, block = [], []
    for line in read(path).splitlines() + [""]:
        if line.startswith("|"):
            block.append([c.strip() for c in line.strip("|").split("|")])
        elif block:
            found.append((block[0], block[2:]))
            block = []
    return found


def table(path, *first_header):
    for header, rows in tables(path):
        if header[:len(first_header)] == list(first_header):
            return rows
    errors.append(f"{path}: no table with header {first_header}")
    return []


def code(cell):
    return re.findall(r"`([^`]+)`", cell)


core_src = read("ovos_media_plugin_vlc/__init__.py")
legacy_src = read("ovos_media_plugin_vlc/audio.py")
core = ast.parse(core_src)
classes = {n.name: n for n in core.body if isinstance(n, ast.ClassDef)}
base = {n.name: n for n in classes["VlcBaseService"].body
        if isinstance(n, ast.FunctionDef)}
project = tomllib.loads(read("pyproject.toml"))["project"]
entry_points = project["entry-points"]

# entry points
rows = table("docs/configuration.md", "Group", "Name")
documented = {(code(r[0])[0], code(r[1])[0], code(r[2])[0]) for r in rows}
source = {(group, name, target.split(":")[-1])
          for group, names in entry_points.items()
          for name, target in names.items()}
same("entry points", documented, source)

# config keys and defaults
keys = {}
for node in ast.walk(core):
    if isinstance(node, ast.Call) and ast.unparse(node.func) == "self.config.get":
        keys[node.args[0].value] = json.dumps(node.args[1].value)
for page in ("README.md", "docs/configuration.md"):
    rows = table(page, "Key", "Default")
    same(f"{page} config keys", {code(r[0])[0]: code(r[1])[0] for r in rows}, keys)

# normal volume
volumes = {str(n.args[0].value) for n in ast.walk(core)
           if isinstance(n, ast.Call)
           and ast.unparse(n.func) == "self.player.audio_set_volume"
           and isinstance(n.args[0], ast.Constant)}
documented = set(re.findall(r"normal volume is fixed at `(\d+)`",
                            read("docs/configuration.md")))
same("normal volume", documented, volumes)

# playback events
source = set()
for node in ast.walk(base["_init_vlc"]):
    if isinstance(node, ast.Call) and ast.unparse(node.func) == "self.vlc_events.event_attach":
        vlc_event = node.args[0].attr
        method = node.args[1].attr
        body = ast.unparse(base[method])
        if "PlaybackEvent." in body:
            event = re.search(r"PlaybackEvent\.(\w+)", body).group(1)
        elif "error=" in body:
            event = "ERROR"
        elif "_stop_requested" in body:
            event = "STOPPED"
        else:
            event = "END_OF_MEDIA"
        source.add((event, vlc_event, method))
rows = table("docs/events.md", "Event", "When")
documented = {(code(r[0])[0], code(r[2])[0], code(r[3])[0]) for r in rows}
same("playback events", documented, source)
payload = re.findall(r'error="([^"]+)"', core_src)
same("error payload", re.findall(r"Payload: `([^`]+)`", read("docs/events.md")), payload)

# URI schemes, capabilities, instances, dependencies
schemes = ast.literal_eval(base["supported_uris"].body[-1].value)
rows = {r[0]: r for r in table("docs/requirements.md", "Item", "Value")}
same("URI schemes", code(rows["URI schemes"][1]), schemes)
same("Python dependencies", code(rows["Python dependencies"][1]), project["dependencies"])
flags = {t.id: n.value.value for n in classes["VlcBaseService"].body
         if isinstance(n, ast.Assign) for t in n.targets}
for item, flag in (("Seek", "can_seek"), ("Pause", "can_pause")):
    same(item, code(rows[item][1]), [f"{flag} = {flags[flag]}"])
instances = re.findall(r'vlc\.Instance\("([^"]*)"\)', core_src)
same("libVLC instances",
     sorted(code(rows[i][1])[0] for i in ("Audio instance", "Video instance")),
     sorted(f'vlc.Instance("{a}")' for a in instances))

# legacy service
accepted = re.search(r"get\('type'\) in (\[[^\]]*\])", legacy_src).group(1)
rows = {r[0]: r for r in table("docs/legacy-audio.md", "Item", "Value")}
same("legacy types", code(rows["Accepted `type` values"][1]), ast.literal_eval(accepted))
active = re.search(r"get\('active', (\w+)\)", legacy_src).group(1)
same("legacy active default", code(rows["`active` default"][1]), [active.lower()])
warning = re.findall(r'LOG\.warning\("([^"]+)"\)', legacy_src)
same("legacy warning", re.findall(r"logs `([^`]+)`", read("docs/legacy-audio.md")), warning)
handled = set(re.findall(r"event == PlaybackEvent\.(\w+)", legacy_src))
rows = table("docs/legacy-audio.md", "Event", "Call")
documented = {code(r[0])[0] for r in rows if r[1] != "none"}
same("legacy events", documented, handled)

# JSON blocks: each module name is a declared entry point of its type
pages = ["README.md"] + sorted(f"docs/{p.name}" for p in DOCS.glob("*.md"))
blocks = 0
for page in pages:
    for block in re.findall(r"```json\n(.*?)```", read(page), re.S):
        blocks += 1
        config = json.loads(block)
        media = config.get("media", {})
        for kind in ("audio", "video"):
            names = set(entry_points[f"opm.media.{kind}"])
            for entry in media.get(f"{kind}_players", {}).values():
                if entry["module"] not in names:
                    errors.append(f"{page}: unknown {kind} module {entry['module']}")
            players = media.get(f"{kind}_players", {})
            for name in media.get(f"preferred_{kind}_services", []):
                if name not in names | set(players) | {"vlc"}:
                    errors.append(f"{page}: unknown {kind} backend {name}")
        for entry in config.get("Audio", {}).get("backends", {}).values():
            if entry["type"] not in ast.literal_eval(accepted):
                errors.append(f"{page}: unknown legacy type {entry['type']}")
print(f"ok  JSON blocks parsed: {blocks}")

# the index lists every page
linked = set(re.findall(r"\]\(([a-z0-9-]+\.md)\)", read("docs/index.md")))
same("index pages", linked, {p.name for p in DOCS.glob("*.md")} - {"index.md"})

for error in errors:
    print(f"FAIL {error}")
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
