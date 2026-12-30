"""The guides on docs.w4ve.xyz: Markdown that lives next to the code it explains.

A guide is a folder of .md files in its own repository (``docs/guide/`` in w4ve
and in WaveChat), with a Spanish copy under ``es/``. GitHub shows those files
as they are; this module turns the same files into pages of the site, so there
is one text and two places to read it, never two texts that drift apart.

Only the Markdown the guides actually use is understood: headings, paragraphs,
lists (nested, with code blocks inside), fenced code, tables, block quotes,
images, and **bold**, *italic*, `code` and links inline. Anything else comes
out as text, escaped, which is ugly but never wrong.

Standard library only, same rule as the rest of the repo.
"""

import html
import re
import shutil
from pathlib import Path


# (slug, English name, Spanish name, repository URL, pages in reading order)
GUIDES = [
    ("w4ve", "W4VE", "W4VE", "https://github.com/CodeW4VE/w4ve",
     ["index", "first-server", "how-it-works", "everyday", "from-mcdr",
      "reference", "troubleshooting", "fixes"]),
    ("wavechat", "WaveChat", "WaveChat", "https://github.com/CodeW4VE/WaveChat",
     ["index", "how-it-works", "under-the-hood", "playing", "run-your-own", "discord",
      "troubleshooting"]),
]

# Guides whose repository is private: the site never links into them, because
# a link that answers 404 to everybody but us is worse than no link.
PRIVATE = set()

# Which catalog pieces a guide explains, so their pages can point at it.
GUIDE_FOR_PIECE = {"wavemotes": "wavechat", "wavechat-server": "wavechat",
                   "w4ve": "w4ve", "w4ve-core": "w4ve"}


def esc(text):
    return html.escape(str(text), quote=True)


def gh_slug(text):
    """The id GitHub gives a heading, so `playing.md#emotes` lands in the same
    place on GitHub and here: lowercase, punctuation out (letters of any
    alphabet stay, so "Música" is "música"), spaces to hyphens."""
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


class Page:
    """One .md file, rendered: its title (the first # heading) and its body."""

    def __init__(self, title, body, fallback):
        self.title, self.body, self.fallback = title, body, fallback


class Renderer:
    """Markdown to HTML for one page. ``link`` and ``image`` turn the targets
    written for GitHub into targets that work on the site."""

    def __init__(self, link, image):
        self.link, self.image = link, image
        self.ids = set()

    # ------------------------------------------------------------- inline
    def inline(self, text):
        codes = []

        def keep_code(m):
            codes.append(f"<code>{esc(m.group(1))}</code>")
            return f"\x00{len(codes) - 1}\x00"

        text = re.sub(r"`([^`]+)`", keep_code, text)
        out = esc(text)
        out = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)",
                     lambda m: f'<img src="{esc(self.image(html.unescape(m.group(2))))}" '
                               f'alt="{m.group(1)}" loading="lazy">', out)
        out = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
                     lambda m: f'<a href="{esc(self.link(html.unescape(m.group(2))))}">'
                               f"{m.group(1)}</a>", out)
        out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
        out = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", out)
        return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], out)

    # -------------------------------------------------------------- blocks
    def heading(self, level, text):
        inner = self.inline(text)
        hid, n = gh_slug(text) or "section", 2
        base = hid
        while hid in self.ids:
            hid, n = f"{base}-{n}", n + 1
        self.ids.add(hid)
        return f'<h{level} id="{esc(hid)}">{inner}</h{level}>'

    def table(self, rows):
        def cells(row):
            row = row.strip().strip("|")
            return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", row)]

        head, body = cells(rows[0]), [cells(r) for r in rows[2:]]
        out = ["<table><thead><tr>"]
        out += [f"<th>{self.inline(c)}</th>" for c in head]
        out.append("</tr></thead><tbody>")
        for r in body:
            out.append("<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in r) + "</tr>")
        out.append("</tbody></table>")
        return "".join(out)

    def blocks(self, lines):
        out, i = [], 0
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            if not stripped:
                i += 1
                continue
            if stripped.startswith("```"):
                lang = stripped[3:].strip()
                j = i + 1
                code = []
                while j < len(lines) and not lines[j].strip().startswith("```"):
                    code.append(lines[j])
                    j += 1
                cls = f' class="language-{esc(lang)}"' if lang else ""
                out.append(f"<pre><code{cls}>{esc(chr(10).join(code))}</code></pre>")
                i = j + 1
                continue
            if re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", stripped):
                out.append("<hr>")
                i += 1
                continue
            m = re.match(r"(#{1,4})\s+(.*)", stripped)
            if m:
                out.append(self.heading(len(m.group(1)), m.group(2).strip()))
                i += 1
                continue
            if stripped.startswith(">"):
                quote = []
                while i < len(lines) and lines[i].strip().startswith(">"):
                    quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                out.append('<div class="callout callout--info">'
                           + self.blocks(quote) + "</div>")
                continue
            if stripped.startswith("|") and i + 1 < len(lines) \
                    and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
                rows = []
                while i < len(lines) and lines[i].strip().startswith("|"):
                    rows.append(lines[i])
                    i += 1
                out.append('<div class="tablewrap">' + self.table(rows) + "</div>")
                continue
            m = re.match(r"^(\s*)([-*]|\d+\.)\s+", line)
            if m:
                block, i = self.list_block(lines, i)
                out.append(block)
                continue
            m = re.fullmatch(r"!\[([^\]]*)\]\(([^)\s]+)\)", stripped)
            if m:
                out.append(f'<figure><img src="{esc(self.image(m.group(2)))}" '
                           f'alt="{esc(m.group(1))}" loading="lazy"></figure>')
                i += 1
                continue
            para = []
            while i < len(lines) and lines[i].strip() and not self.starts_block(lines, i):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{self.inline(' '.join(para))}</p>")
        return "\n".join(out)

    @staticmethod
    def starts_block(lines, i):
        s = lines[i].strip()
        return (s.startswith(("```", ">", "#")) or re.match(r"^([-*]|\d+\.)\s+", s)
                or re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", s)
                or (s.startswith("|") and i + 1 < len(lines)
                    and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1])))

    def list_block(self, lines, i):
        first = re.match(r"^(\s*)([-*]|\d+\.)\s+", lines[i])
        indent, ordered = len(first.group(1)), first.group(2)[0].isdigit()
        items = []
        while i < len(lines):
            m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
            if not m or len(m.group(1)) != indent:
                break
            body_indent = len(m.group(0)) - len(m.group(3))
            item = [m.group(3)]
            i += 1
            # The item goes on while lines are indented under it; a blank line
            # only ends it if what follows is not indented.
            while i < len(lines):
                nxt = lines[i]
                if not nxt.strip():
                    if i + 1 < len(lines) and lines[i + 1].strip() \
                            and len(lines[i + 1]) - len(lines[i + 1].lstrip()) > indent:
                        item.append("")
                        i += 1
                        continue
                    break
                lead = len(nxt) - len(nxt.lstrip())
                if lead <= indent and re.match(r"^\s*([-*]|\d+\.)\s+", nxt):
                    break
                if lead <= indent and not item[-1] == "":
                    item.append(nxt.strip())  # a lazy continuation line
                    i += 1
                    continue
                if lead <= indent:
                    break
                item.append(nxt[min(lead, body_indent):])
                i += 1
            items.append(item)
            while i < len(lines) and not lines[i].strip():
                if i + 1 < len(lines) and re.match(
                        r"^\s{%d}([-*]|\d+\.)\s+" % indent, lines[i + 1]) \
                        and len(lines[i + 1]) - len(lines[i + 1].lstrip()) == indent:
                    i += 1
                else:
                    break
        tag = "ol" if ordered else "ul"
        parts = []
        for item in items:
            text_lines, rest = [], []
            for k, l in enumerate(item):
                if not l.strip() or self.starts_block(item, k):
                    rest = item[k:]
                    break
                text_lines.append(l.strip())
            inner = self.inline(" ".join(text_lines))
            if rest:
                inner += self.blocks(rest)
            parts.append(f"<li>{inner}</li>")
        return f"<{tag}>{''.join(parts)}</{tag}>", i


def render(md_path, link, image):
    """(title, html) of one Markdown file."""
    text = Path(md_path).read_text()
    lines = text.splitlines()
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), Path(md_path).stem)
    return title, Renderer(link, image).blocks(lines)


def build(out, langs, sources, page_fn, up_for, menu_fn=None):
    """Write every guide page for every language. ``sources`` maps a guide
    slug to the folder holding its .md files; a guide without a folder is
    skipped with a warning, like the command reference without a CLI.

    Returns {slug: [(page, {lang_code: title})]} for the sidebar and the home
    page, built before any page is written so every page has the whole menu."""
    found = {}
    for slug, name_en, name_es, repo, pages in GUIDES:
        src = sources.get(slug)
        if not src or not Path(src, "index.md").exists():
            print(f"  ! guide {slug}: no folder with index.md ({src})")
            continue
        found[slug] = (Path(src).resolve(), repo, pages, {"en": name_en, "es": name_es})
        img = Path(src) / "img"
        if img.is_dir():
            shutil.copytree(img, Path(out) / "guide" / slug / "img", dirs_exist_ok=True)

    menu = {}
    for slug, (src, repo, pages, names) in found.items():
        menu[slug] = []
        for p in pages:
            titles = {}
            for lang in langs:
                f = src / lang.code / f"{p}.md" if lang.code != "en" else src / f"{p}.md"
                if not f.exists():
                    f = src / f"{p}.md"
                if f.exists():
                    titles[lang.code] = render(f, lambda x: x, lambda x: x)[0]
            if titles:
                menu[slug].append((p, titles))
    if menu_fn:
        menu_fn(menu, {slug: v[3] for slug, v in found.items()})

    for slug, (src, repo, pages, names) in found.items():
        repo_root = src.parent.parent
        for lang in langs:
            for p, _ in menu[slug]:
                localized = src / lang.code / f"{p}.md"
                md = localized if lang.code != "en" and localized.exists() else src / f"{p}.md"
                path = f"guide/{slug}/{p}.html"
                up = up_for(lang, path)

                def link(target, md=md):
                    if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                        return target
                    path_part, _, anchor = target.partition("#")
                    anchor = f"#{anchor}" if anchor else ""
                    dest = (md.parent / path_part).resolve()
                    if dest.suffix == ".md" and dest.stem in pages and \
                            dest.parent in (src, src / lang.code, src / "es"):
                        return f"{dest.stem}.html{anchor}"
                    try:
                        rel = dest.relative_to(repo_root).as_posix()
                    except ValueError:
                        return target
                    return f"{repo}/blob/main/{rel}{anchor}"

                def image(target, md=md, up=up):
                    if re.match(r"^[a-z]+:", target):
                        return target
                    dest = (md.parent / target).resolve()
                    if dest.parent == src / "img":
                        return f"{up}guide/{slug}/img/{dest.name}"
                    try:
                        rel = dest.relative_to(repo_root).as_posix()
                    except ValueError:
                        return target
                    return f"{repo.replace('github.com', 'raw.githubusercontent.com')}/main/{rel}"

                title, body = render(md, link, image)
                fallback = lang.code != "en" and md == src / f"{p}.md"
                page_fn(lang, path, title, body, slug, p, fallback)
    return menu
