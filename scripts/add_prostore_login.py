"""Add ProStore Login CTA to the right of Search Products on every page."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
SEARCH_URL = "https://metroprintedproducts.espwebsites.com/"
LOGIN_URL = "https://proformaprostores.com/Login"

# Normalize newlines so Windows/LF copies of this script both match HTML.
mobile_old = (
    '          <li class="nav-search-mobile">\n'
    f'            <a class="btn btn-search" href="{SEARCH_URL}" target="_blank" rel="noopener noreferrer">Search Products</a>\n'
    "          </li>"
)

mobile_new = (
    '          <li class="nav-search-mobile">\n'
    f'            <a class="btn btn-search" href="{SEARCH_URL}" target="_blank" rel="noopener noreferrer">Search Products</a>\n'
    "          </li>\n"
    '          <li class="nav-search-mobile">\n'
    f'            <a class="btn btn-search" href="{LOGIN_URL}" target="_blank" rel="noopener noreferrer">ProStore Login</a>\n'
    "          </li>"
)

desktop_re = re.compile(
    r'      <a class="btn btn-search btn-search-desktop" href="'
    + re.escape(SEARCH_URL)
    + r'" target="_blank" rel="noopener noreferrer">\s*'
    r"(?:<!-- Magnifying glass icon -->\s*)?"
    r'<svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true">\s*'
    r'<circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="2"/>\s*'
    r'<path d="M20 20l-3\.5-3\.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>\s*'
    r"</svg>\s*"
    r"Search Products\s*"
    r"</a>",
    re.MULTILINE,
)

desktop_new = (
    "      <!-- Header CTAs: Search Products, then ProStore Login to its right -->\n"
    '      <div class="header-actions">\n'
    f'        <a class="btn btn-search btn-search-desktop" href="{SEARCH_URL}" target="_blank" rel="noopener noreferrer">\n'
    '          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true">\n'
    '            <circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="2"/>\n'
    '            <path d="M20 20l-3.5-3.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>\n'
    "          </svg>\n"
    "          Search Products\n"
    "        </a>\n"
    f'        <a class="btn btn-search btn-search-desktop" href="{LOGIN_URL}" target="_blank" rel="noopener noreferrer">\n'
    "          ProStore Login\n"
    "        </a>\n"
    "      </div>"
)


def main() -> None:
    for path in sorted(root.glob("*.html")):
        raw = path.read_bytes()
        has_bom = raw.startswith(b"\xef\xbb\xbf")
        text = raw.decode("utf-8-sig")
        # Compare against LF-normalized content; write back with original newline style.
        newline = "\r\n" if "\r\n" in text else "\n"
        norm = text.replace("\r\n", "\n")

        if "ProStore Login" in norm:
            print("skip (already has):", path.name)
            continue
        if mobile_old not in norm:
            print("MOBILE MISS:", path.name)
            continue

        norm = norm.replace(mobile_old, mobile_new, 1)
        norm, n = desktop_re.subn(desktop_new, norm, count=1)
        if n != 1:
            print("DESKTOP MISS:", path.name, "n=", n)
            continue

        out_text = norm.replace("\n", newline) if newline != "\n" else norm
        out = out_text.encode("utf-8")
        if has_bom:
            out = b"\xef\xbb\xbf" + out
        path.write_bytes(out)
        print("updated", path.name)


if __name__ == "__main__":
    main()
