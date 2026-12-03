from pathlib import Path
import re

target_dir = Path(__file__).resolve().parent
index_file = target_dir / "index.html"

# Count .html files in the project directory and its subdirectories
html_count = sum(1 for item in target_dir.rglob("*.html") if item.is_file())

html = index_file.read_text(encoding="utf-8")
pattern = r'<p id="html-count">.*?</p>'
replacement = f'<p id="html-count">จำนวนไฟล์ .html: {html_count}</p>'

if re.search(pattern, html, flags=re.DOTALL):
    html = re.sub(pattern, replacement, html, flags=re.DOTALL)
else:
    marker = "<body>"
    html = html.replace(marker, marker + "\n    " + replacement, 1)

index_file.write_text(html, encoding="utf-8")

print(f"Total .html files: {html_count}")