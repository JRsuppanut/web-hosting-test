from pathlib import Path

target_dir = Path("./sample_folder")

# Count .html files in the top-level directory (use rglob for subdirectories)
html_count = sum(1 for item in target_dir.glob("*.html") if item.is_file())

print(f"Total .html files: {html_count}")