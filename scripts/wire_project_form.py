"""Point Start-a-Project CTAs at the Microsoft Form; remove unused modal markup."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
FORM_URL = "https://forms.cloud.microsoft/r/cN8DgVwJJU"

# Match any data-open-project button (keeps classes + inner HTML).
button_re = re.compile(
    r'<button\s+type="button"\s+class="([^"]*)"\s+data-open-project>(.*?)</button>',
    re.DOTALL,
)

# Drop both project dialogs wherever they appear.
dialog_re = re.compile(
    r"\s*(?:<!--[^>]*custom-project[^>]*-->\s*)?"
    r'<dialog class="modal" id="custom-project"[\s\S]*?</dialog>\s*'
    r"(?:<!--[\s\S]*?-->\s*)?"
    r'<dialog class="modal" id="project-sent"[\s\S]*?</dialog>',
    re.IGNORECASE,
)


def button_to_link(match: re.Match) -> str:
    classes = match.group(1)
    inner = match.group(2).strip()
    # Note: open the Microsoft Form in a new tab — same pattern as Search Products.
    return (
        f'<a class="{classes}" href="{FORM_URL}" '
        f'target="_blank" rel="noopener noreferrer">{inner}</a>'
    )


def main() -> None:
    for path in sorted(root.glob("*.html")):
        raw = path.read_bytes()
        has_bom = raw.startswith(b"\xef\xbb\xbf")
        text = raw.decode("utf-8-sig")
        newline = "\r\n" if "\r\n" in text else "\n"
        norm = text.replace("\r\n", "\n")

        before = norm
        norm, n_btn = button_re.subn(button_to_link, norm)
        norm, n_dlg = dialog_re.subn("\n", norm)

        if norm == before:
            print("unchanged:", path.name)
            continue

        out_text = norm.replace("\n", newline) if newline != "\n" else norm
        out = out_text.encode("utf-8")
        if has_bom:
            out = b"\xef\xbb\xbf" + out
        path.write_bytes(out)
        print(f"updated {path.name}: buttons={n_btn} dialogs_removed={n_dlg}")


if __name__ == "__main__":
    main()
