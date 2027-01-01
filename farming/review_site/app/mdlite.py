"""A very small Markdown-to-HTML converter for the project's own guide files (headings, paragraphs,
lists, tables, links, bold, italics, code). Everything is HTML-escaped first; only http(s) links
become clickable."""
import html
import re

_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")


def inline(text: str) -> str:
    t = html.escape(text, quote=True)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = _LINK.sub(lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener noreferrer nofollow">{m.group(1)}</a>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*([^*\s][^*]*)\*(?!\w)", r"<i>\1</i>", t)
    return t


def render(md: str) -> str:
    out, para, lines = [], [], md.splitlines()
    i = 0

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            flush(); i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush()
            level = min(len(m.group(1)) + 1, 4)
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1; continue
        if s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip()); i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c or "--") for c in r)]
            if cells:
                head, body = cells[0], cells[1:]
                out.append('<div class="table-wrap"><table><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr>"
                           + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
                           + "</table></div>")
            continue
        if re.match(r"^([-*]|\d+\.)\s+", s):
            flush()
            ordered = bool(re.match(r"^\d+\.", s))
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines) and lines[i].strip() and (re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]) or lines[i].startswith("  ")):
                l = lines[i]
                mm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", l)
                if mm:
                    items.append([len(mm.group(1)), mm.group(3)])
                elif items:
                    items[-1][1] += " " + l.strip()
                i += 1
            base = items[0][0] if items else 0
            html_ = [f"<{tag}>"]
            sub_open = False
            for indent, text in items:
                if indent > base and not sub_open:
                    html_.append("<ul>"); sub_open = True
                elif indent <= base and sub_open:
                    html_.append("</ul>"); sub_open = False
                html_.append(f"<li>{inline(text)}</li>")
            if sub_open:
                html_.append("</ul>")
            html_.append(f"</{tag}>")
            out.append("".join(html_))
            continue
        para.append(s)
        i += 1
    flush()
    return "\n".join(out)
