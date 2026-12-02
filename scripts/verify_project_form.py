from pathlib import Path

root = Path(__file__).resolve().parents[1]
for path in sorted(root.glob("*.html")):
    text = path.read_text(encoding="utf-8-sig")
    print(
        path.name,
        "open=",
        text.count("data-open-project"),
        "dialog=",
        text.count('id="custom-project"'),
        "sent=",
        text.count('id="project-sent"'),
        "form=",
        text.count("forms.cloud.microsoft/r/cN8DgVwJJU"),
    )
