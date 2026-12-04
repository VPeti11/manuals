
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent

files = sorted(
    p for p in ROOT.glob("*.txt")
    if p.name != "ls.txt"
)

header_path = ROOT / "assets" / "header.html"
header = header_path.read_text(encoding="utf-8") if header_path.exists() else ""

html = f"""<!DOCTYPE html>
<html lang="hu">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Linux Kézikönyvek</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    {header}

    <main>
        <h1>Linux Kézikönyvek</h1>
        <ul class="file-list">
"""

for file in files:
    name = escape(file.stem.replace("_", " "))
    filename = escape(file.name)

    html += f"""
            <li>
                <a href="{filename}">{name}</a>
                <a class="raw" href="{filename}">[TXT]</a>
            </li>
"""

html += """
        </ul>
    </main>
</body>
</html>
"""

(ROOT / "index.html").write_text(html, encoding="utf-8")

# Generate a plain-text directory listing for curl
(ROOT / "ls.txt").write_text(
    "".join(f"{p.name}\\n" for p in files),
    encoding="utf-8"
)

print(f"Generated index.html with {len(files)} files.")

