"""A product's guide as sections: markdown pages cut at their headings, with the public address of each section.

The screen a page or section describes is data in the guide itself: page front matter ``appScreen: {route: "/settings", label: "Settings"}``, or one comment
line right under a heading, ``<!-- appScreen: /settings | Settings -->``, for a section on a different screen than its page."""
import os
import re
import unicodedata
from dataclasses import dataclass
from typing import Callable, Dict, List, Mapping, Optional, Tuple

ROOT_PAGE = "index.md"
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*#*\s*$")
# A guide links its own pages by site path (``[Habits](/guide/habits#x)``) or by same-page anchor.
LOCAL_LINK_RE = re.compile(r"\]\((/[^)\s]*|#[^)\s]*)\)")
SCREEN_MARKER_RE = re.compile(r"^\s*<!--\s*appScreen:\s*(/\S*)\s*\|\s*(.+?)\s*-->\s*$")


def heading_anchor(heading: str) -> str:
    """The id a VitePress docs site gives a heading (@mdit-vue/shared slugify), applied to the heading's rendered text, so "Today's Actions" is
    ``today-s-actions`` and "4. Report" is ``_4-report``."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading or "")  # a link renders as its text
    text = unicodedata.normalize("NFKD", text)
    text = re.sub(r"[\u0300-\u036f]", "", text)
    text = re.sub(r"[\u0000-\u001f]", "", text)
    text = re.sub(r"[\s~`!@#$%^&*()\-_+=\[\]{}|\\;:\"'“”‘’<>,.?/]+", "-", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    text = re.sub(r"^(\d)", r"_\1", text)
    return text.lower()


@dataclass
class GuideSection:
    rel_path: str
    page_title: str
    heading: str
    body: str
    app_screen: Optional[Dict[str, str]] = None
    goes_on: Tuple[str, ...] = ()       # headings of the page after this section that were not read

    def url(self, address: Callable[[str], str]) -> str:
        base = address(self.rel_path)
        anchor = heading_anchor(self.heading)
        return f"{base}#{anchor}" if anchor and self.heading != self.page_title else base


def page_path(rel_path: str) -> str:
    """The address used when the caller gives none: the page's own path."""
    return rel_path


def absolute_guide_links(text: str, rel_path: str, address: Callable[[str], str]) -> str:
    """Rewrite the guide's site-relative links to full public addresses. A model copies a link as it reads it; a bare ``/guide/habits`` is not an
    address a link check can verify, so the reader would get a removed link in place of a real page."""
    page = address(rel_path)
    origin = address(ROOT_PAGE)

    def absolute(match):
        target = match.group(1)
        return f"]({page}{target})" if target.startswith("#") else f"]({origin}{target})"

    return LOCAL_LINK_RE.sub(absolute, text)


def page_screen(front: str) -> Optional[Dict[str, str]]:
    """The ``appScreen`` of a page's front matter text, or None when it has none or is malformed."""
    import yaml
    try:
        data = yaml.safe_load(front) or {}
    except yaml.YAMLError:
        return None
    screen = data.get("appScreen") if isinstance(data, dict) else None
    if isinstance(screen, dict) and str(screen.get("route") or "").startswith("/") and screen.get("label"):
        return {"route": str(screen["route"]), "label": str(screen["label"])}
    return None


def split_guide_page(rel_path: str, text: str) -> List[GuideSection]:
    """Split one markdown page into heading sections (code fences ignored; front matter read only for its ``appScreen``, which every section of the
    page carries unless its own marker says otherwise)."""
    lines = text.splitlines()
    default_screen = None
    if lines and lines[0].strip() == "---":
        end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), 0)
        default_screen = page_screen("\n".join(lines[1:end]))
        lines = lines[end + 1:]
    sections: List[GuideSection] = []
    page_title = os.path.splitext(os.path.basename(rel_path))[0].replace("-", " ").title()
    heading, body, in_fence, screen = None, [], False, default_screen

    def flush():
        content = "\n".join(body).strip()
        if heading is not None and content:
            sections.append(GuideSection(rel_path, page_title, heading, content, screen))

    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        match = None if in_fence else HEADING_RE.match(line)
        marker = None if in_fence else SCREEN_MARKER_RE.match(line)
        if match:
            flush()
            heading, body, screen = match.group(2).strip(), [], default_screen
            if len(match.group(1)) == 1:
                page_title = heading
        elif marker:
            screen = {"route": marker.group(1), "label": marker.group(2)}
        else:
            body.append(line)
    flush()
    return sections


def guide_sections(pages: Mapping[str, str]) -> List[GuideSection]:
    """Every section of every page, in the order the pages are given."""
    return [section for rel_path, text in pages.items() for section in split_guide_page(rel_path, text)]


def guide_pages(folder: str) -> Dict[str, str]:
    """The markdown pages under ``folder`` by path from it (empty when there is no such folder)."""
    pages: Dict[str, str] = {}
    for root, _dirs, files in os.walk(folder) if folder else ():
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            full = os.path.join(root, name)
            with open(full, encoding="utf-8") as handle:
                pages[os.path.relpath(full, folder).replace(os.sep, "/")] = handle.read()
    return pages
