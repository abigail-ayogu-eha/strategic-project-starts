#!/usr/bin/env python3
"""Minimal, dependency-free Markdown -> HTML converter for the Strategic
Project Starts docs. Handles: headings, tables, task-list checkboxes,
blockquotes, ordered/unordered lists, bold, inline code, links, horizontal
rules, and passes through raw HTML like <details>/<summary>."""
import html
import re
import sys
from pathlib import Path

INLINE_CODE = re.compile(r"`([^`]+)`")
BOLD = re.compile(r"\*\*([^*]+)\*\*")
ITALIC = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def inline(text: str) -> str:
    # Protect raw HTML tags we want to keep (details/summary/br)
    text = html.escape(text, quote=False)
    text = INLINE_CODE.sub(lambda m: f"<code>{m.group(1)}</code>", text)
    text = BOLD.sub(lambda m: f"<strong>{m.group(1)}</strong>", text)
    text = ITALIC.sub(lambda m: f"<em>{m.group(1)}</em>", text)
    text = LINK.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', text)
    return text


def convert(md: str) -> str:
    lines = md.split("\n")
    out = []
    i = 0
    list_stack = []  # each: {"indent": int, "kind": "ul"/"ol"/"task"}

    def _close_one():
        kind = list_stack.pop()["kind"]
        out.append("</ul>" if kind in ("ul", "task") else "</ol>")

    def close_list():
        while list_stack:
            _close_one()

    def push_item(indent, kind, content):
        # Close any deeper (more-indented) lists first.
        while list_stack and list_stack[-1]["indent"] > indent:
            _close_one()
        # Same indent but different kind -> close and reopen.
        if list_stack and list_stack[-1]["indent"] == indent and list_stack[-1]["kind"] != kind:
            _close_one()
        # Open a new list if we're starting or nesting deeper.
        if not list_stack or list_stack[-1]["indent"] < indent:
            if kind == "task":
                out.append('<ul class="task">')
            elif kind == "ul":
                out.append("<ul>")
            else:
                out.append("<ol>")
            list_stack.append({"indent": indent, "kind": kind})
        out.append(f"<li>{content}</li>")

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Pass-through raw HTML blocks (details/summary)
        if stripped.startswith(("<details", "</details", "<summary", "</summary")):
            close_list()
            out.append(line)
            i += 1
            continue

        # Blockquote note wrapper (> ...)
        if stripped.startswith(">"):
            close_list()
            block = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                block.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>" + convert("\n".join(block)) + "</blockquote>")
            continue

        # Horizontal rule
        if stripped == "---":
            close_list()
            out.append("<hr>")
            i += 1
            continue

        # Named anchors on their own line: <a name="foo"></a>
        anchor_only = re.match(r'^<a\s+name="([^"]+)"></a>$', stripped)
        if anchor_only:
            close_list()
            out.append(f'<span id="{anchor_only.group(1)}"></span>')
            i += 1
            continue

        # Headings (may contain an inline <a name="..."> anchor)
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            close_list()
            level = len(m.group(1))
            raw = m.group(2)
            named = re.search(r'<a\s+name="([^"]+)"></a>', raw)
            text = re.sub(r'<a\s+name="[^"]+"></a>', "", raw).strip()
            anchor = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
            extra = f' id="{named.group(1)}"' if named else ""
            if named:
                out.append(f'<span id="{named.group(1)}"></span>')
            out.append(f'<h{level} id="{anchor}">{inline(text)}</h{level}>')
            i += 1
            continue

        # Tables
        if "|" in line and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]):
            close_list()
            header = [c.strip() for c in stripped.strip("|").split("|")]
            out.append("<table><thead><tr>")
            out.extend(f"<th>{inline(c)}</th>" for c in header)
            out.append("</tr></thead><tbody>")
            i += 2
            while i < len(lines) and "|" in lines[i]:
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>")
                i += 1
            out.append("</tbody></table>")
            continue

        # Task list / unordered list
        tm = re.match(r"^(\s*)[-*]\s+\[( |x|X)\]\s+(.*)$", line)
        if tm:
            checked = "checked" if tm.group(2).lower() == "x" else ""
            content = f'<input type="checkbox" disabled {checked}> {inline(tm.group(3))}'
            push_item(len(tm.group(1)), "task", content)
            i += 1
            continue

        um = re.match(r"^(\s*)[-*]\s+(.*)$", line)
        if um:
            push_item(len(um.group(1)), "ul", inline(um.group(2)))
            i += 1
            continue

        om = re.match(r"^(\s*)\d+\.\s+(.*)$", line)
        if om:
            push_item(len(om.group(1)), "ol", inline(om.group(2)))
            i += 1
            continue

        # Blank line
        if stripped == "":
            close_list()
            i += 1
            continue

        # Paragraph
        close_list()
        out.append(f"<p>{inline(stripped)}</p>")
        i += 1

    close_list()
    return "\n".join(out)


STYLE = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root { --fg:#1a1a1a; --muted:#666; --accent:#2563eb; --border:#e2e2e2; --bg:#fff; --code:#f4f4f5; }
body { font-family:"Manrope",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  line-height:1.6; color:var(--fg); background:var(--bg); max-width:860px; margin:0 auto; padding:48px 24px; }
h1 { font-size:2rem; border-bottom:2px solid var(--border); padding-bottom:.3em; }
h2 { font-size:1.5rem; margin-top:2em; border-bottom:1px solid var(--border); padding-bottom:.2em; }
h3 { font-size:1.2rem; margin-top:1.6em; }
h4 { font-size:1.05rem; color:var(--muted); }
a { color:var(--accent); text-decoration:none; } a:hover { text-decoration:underline; }
code { background:var(--code); padding:.15em .4em; border-radius:4px; font-size:.9em; }
blockquote { border-left:4px solid var(--accent); margin:1em 0; padding:.5em 1em; background:#f8fafc;
  color:#334155; border-radius:0 6px 6px 0; }
table { border-collapse:collapse; width:100%; margin:1em 0; font-size:.95em; }
th,td { border:1px solid var(--border); padding:8px 12px; text-align:left; vertical-align:top; }
th { background:#f8fafc; }
hr { border:none; border-top:1px solid var(--border); margin:2em 0; }
ul.task { list-style:none; padding-left:1.2em; }
ul.task li input { margin-right:.5em; }
details { margin:.6em 0; border:1px solid var(--border); border-radius:6px; padding:.4em .8em; }
summary { cursor:pointer; font-weight:600; }
li { margin:.2em 0; }
</style>
"""


def build(path: Path) -> Path:
    md = path.read_text()
    title = path.stem.replace("-", " ")
    body = convert(md)
    out = path.with_suffix(".html")
    out.write_text(
        f"<!doctype html><html lang=en><head><meta charset=utf-8>"
        f"<meta name=viewport content='width=device-width,initial-scale=1'>"
        f"<title>{html.escape(title)}</title>{STYLE}</head><body>{body}</body></html>"
    )
    return out


if __name__ == "__main__":
    targets = sys.argv[1:] or [str(p) for p in Path(".").glob("*.md")]
    for t in targets:
        p = Path(t)
        out = build(p)
        print(f"Wrote {out}")
