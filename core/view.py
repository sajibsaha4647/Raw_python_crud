import html
import re

from config import TEMPLATE_DIR

_TAG = re.compile(r"\{\{\{\s*(\w+)\s*\}\}\}|\{\{\s*(\w+)\s*\}\}")


def render(template, **ctx):
    text = (TEMPLATE_DIR / template).read_text(encoding="utf-8")

    def replace(match):
        raw_key, safe_key = match.group(1), match.group(2)
        if raw_key:
            return str(ctx.get(raw_key, ""))
        return html.escape(str(ctx.get(safe_key, "")))

    return _TAG.sub(replace, text)


def page(template, title="", **ctx):
    content = render(template, **ctx)
    return render("layout.html", title=title, content=content)