import html
import re

from config import TEMPLATE_DIR

_TAG = re.compile(r"\{\{\{\s*(\w+)\s*\}\}\}|\{\{\s*(\w+)\s*\}\}")


def render(name, **ctx):
    text = (TEMPLATE_DIR / name).read_text(encoding="utf-8")

    def replace(match):
        raw_key, safe_key = match.group(1), match.group(2)
        if raw_key:
            return str(ctx.get(raw_key, ""))
        return html.escape(str(ctx.get(safe_key, "")))

    return _TAG.sub(replace, text)


def page(name, title="", **ctx):
    content = render(name, **ctx)
    return render("layout.html", title=title, content=content)