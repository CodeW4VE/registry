#!/usr/bin/env python3
"""Render the GitHub org front page (.github/profile/README.md) from index.json.

    python3 render_profile.py            write profile_README.md next to this file
    python3 render_profile.py --publish  commit it to CodeW4VE/.github

Nothing here is written by hand. If a project is missing from the front page,
it is missing from pieces.toml, and that is where you add it.
"""

import argparse
import base64
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
INDEX = HERE / "index.json"
OUTPUT = HERE / "profile_README.md"

DISCORD = "https://discord.gg/keyy8As"
LIVE_MAP = "https://mapmine.w4ve.xyz/"

RAW = "https://raw.githubusercontent.com/CodeW4VE"

# Repositories that are still private. Their piece links to Modrinth, because
# the GitHub link is a 404 for everyone else.
PRIVATE_REPOS = {"CodeW4VE/WaveMotes"}

# Projects with a picture at the top of the page: (piece id, picture). They go in
# pairs, so each pair has pictures of about the same shape.
FEATURED = [
    ("wavemotes", f"{RAW}/WaveChat/main/docs/chat.gif"),
    ("minimap-sync", f"{RAW}/minimap-sync/1.21/docs/img/minimapsync.gif"),
    ("beaconator", f"{RAW}/Beaconator/main/docs/img/beaconator.gif"),
    ("regioncast", f"{RAW}/RegionCast/master/docs/regioncast.gif"),
    ("wavematica", f"{RAW}/WaveMatica/wavematica-1.21/docs/img/wavematica-materials.jpg"),
    ("botinventory-carpet", f"{RAW}/BotInventory-Carpet/main/docs/img/botinventory.gif"),
]

# Public projects that are not catalog pieces yet.
EXTRA = [{
    "id": "wavematica", "name": "WaveMatica", "type": "fabric-mod", "side": "both",
    "origin": "fork", "upstream": "sakura-ryoko/syncmatica", "status": "stable",
    "repo": "CodeW4VE/WaveMatica", "latest": "1.4.1",
    "summary": "Shared Litematica placements with material lists, item checks and Easy Place for water.",
}]

# Order and headings of the front page. Each section is (title, blurb, filter).
SECTIONS = [
    ("Server mods", "Players install nothing.",
     lambda p: p["type"] == "fabric-mod" and p["side"] == "server"),
    ("Client mods", "",
     lambda p: p["type"] == "fabric-mod" and p["side"] == "client"),
    ("Client and server mods", "",
     lambda p: p["type"] == "fabric-mod" and p["side"] == "both"),
    ("Server plugins", "For MCDReforged and W4VE.",
     lambda p: p["type"] in ("mcdr-plugin", "w4ve-package")),
    ("Bots and services", "",
     lambda p: p["type"] in ("discord-bot", "service")),
]


def is_ours(piece):
    return (piece.get("origin") in ("w4ve", "fork")
            and piece.get("status") in ("stable", "beta")
            and not piece.get("private"))


def link(piece):
    repo = piece.get("repo")
    if repo and repo not in PRIVATE_REPOS:
        return f"https://github.com/{repo}"
    if piece.get("modrinth"):
        return f"https://modrinth.com/mod/{piece['modrinth']}"
    return ""


def row(piece):
    url = link(piece)
    label = f"[{piece['name']}]({url})" if url else piece["name"]
    text = piece["summary"]
    if piece.get("origin") == "fork":
        upstream = piece["upstream"]
        text += f" Fork of [{upstream}](https://github.com/{upstream})."
    return f"| {label} | {text} | {(piece.get('latest') or '').split('+')[0]} |"


def featured(pieces):
    cells = []
    for pid, picture in FEATURED:
        p = pieces.get(pid)
        # A picture in a private repository would show broken.
        if not p or not is_ours(p) or p.get("repo") in PRIVATE_REPOS:
            continue
        cells.append((p["name"], link(p), picture))
    cells = cells[:len(cells) - len(cells) % 2]
    out = []
    for i in range(0, len(cells), 2):
        pair = cells[i:i + 2]
        if i == 0:
            out += ["| " + " | ".join(f"[{n}]({u})" for n, u, _ in pair) + " |", "| --- | --- |"]
        else:
            out.append("| " + " | ".join(f"[{n}]({u})" for n, u, _ in pair) + " |")
        out.append("| " + " | ".join(f"[![{n}]({pic})]({u})" for n, u, pic in pair) + " |")
    return out


def render(index):
    pieces = dict(index["pieces"])
    for extra in EXTRA:
        pieces.setdefault(extra["id"], extra)
    out = [
        "# CodeW4VE",
        "",
        "Mods, plugins and tools for technical Minecraft servers. They add to the game "
        "without changing vanilla mechanics.",
        "",
        f"[Documentation](https://docs.w4ve.xyz/) · [Catalog](https://docs.w4ve.xyz/pieces/) · "
        f"[Discord]({DISCORD}) · [MineWave live map]({LIVE_MAP})",
        "",
    ]
    out += featured(pieces)
    out += [
        "",
        "## w4ve",
        "",
        "[w4ve](https://github.com/CodeW4VE/w4ve) installs, runs and maintains a Fabric server "
        "from the command line. It can install every project listed here that is in the "
        "[catalog](https://github.com/CodeW4VE/registry).",
        "",
        "```sh",
        "curl -fsSL https://github.com/CodeW4VE/w4ve/releases/latest/download/get.sh | sh",
        "```",
        "",
        f"![w4ve installing a mod, showing the status and finding a missing jar]({RAW}/w4ve/main/docs/img/w4ve.gif)",
        "",
    ]
    for title, note, keep in SECTIONS:
        rows = [p for p in pieces.values() if is_ours(p) and keep(p)]
        rows.sort(key=lambda p: p["name"].lower())
        if not rows:
            continue
        out += [f"## {title}", ""]
        if note:
            out += [note, ""]
        out += ["| Project | Description | Version |", "| --- | --- | --- |"]
        out += [row(p) for p in rows]
        out.append("")
    out += [
        "## Support",
        "",
        f"Report bugs in the issues of each repository. For questions, use the [Discord]({DISCORD}).",
        "",
    ]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--publish", action="store_true")
    args = ap.parse_args()

    index = json.loads(INDEX.read_text())
    text = render(index)
    OUTPUT.write_text(text)
    print(f"wrote {OUTPUT} ({len(text.splitlines())} lines)")

    if not args.publish:
        print("review it, then re-run with --publish")
        return 0

    current = subprocess.run(
        ["gh", "api", "repos/CodeW4VE/.github/contents/profile/README.md",
         "--jq", ".sha"], capture_output=True, text=True)
    cmd = ["gh", "api", "repos/CodeW4VE/.github/contents/profile/README.md",
           "-X", "PUT", "-f", "message=Regenerate front page from the registry",
           "-f", f"content={base64.b64encode(text.encode()).decode()}"]
    if current.returncode == 0 and current.stdout.strip():
        cmd += ["-f", f"sha={current.stdout.strip()}"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        print(out.stderr, file=sys.stderr)
        return 1
    print("published to CodeW4VE/.github")
    return 0


if __name__ == "__main__":
    sys.exit(main())
