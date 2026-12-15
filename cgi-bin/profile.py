#!/usr/bin/env python3
from datetime import datetime
import html
import os
import xml.etree.ElementTree as ET
from urllib.parse import parse_qs

# Read query parameter from URL (e.g., ?guest=Suppanut)
query_string = os.environ.get("QUERY_STRING", "")
params = parse_qs(query_string)
guest_name = html.escape(params.get("guest", ["Guest"])[0])

# Current server timestamp generated dynamically on each request
server_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Parse info.xml in the parent directory
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
xml_path = os.path.join(base_dir, "info.xml")

tree = ET.parse(xml_path)
root = tree.getroot()

name = html.escape(root.findtext("name", default=""))
hobby = html.escape(root.findtext("hobby", default=""))
movie_title = html.escape(root.findtext("movie/title", default=""))
movie_link = html.escape(root.findtext("movie/link", default="#"))
music_title = html.escape(root.findtext("music/title", default=""))
music_link = html.escape(root.findtext("music/link", default="#"))
back_link = html.escape(
    root.findtext("back/link", default="https://s6801012610413-commits.github.io/Our_team/")
)

print("Content-Type: text/html; charset=utf-8")
print()

print(f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{name}</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/s6801012610413-commits/Our_team@main/style.css">
</head>
<body>
    <p><strong>Server Time:</strong> {server_time}</p>
    <p><strong>Hello, {guest_name}!</strong></p>

    <form method="GET" action="/cgi-bin/profile.py">
        <input type="text" name="guest" placeholder="Enter your name" required>
        <button type="submit">Submit</button>
    </form>

    <hr>
    <h1>{name}</h1>
    <p>{hobby}</p>

    <p>{movie_title}</p>
    <a href="{movie_link}">Transformers 4 trailer</a>

    <p>{music_title}</p>
    <a href="{music_link}">SLOW DANCING IN THE DARK</a>

    <p><a href="{back_link}">Back</a></p>
</body>
</html>""")
