import xml.etree.ElementTree as ET

# Step 1: Load and parse the XML file into a tree structure
tree = ET.parse("info.xml")

# Step 2: Get the root element (<introduction>)
root = tree.getroot()
print("Root tag:", root.tag)

# Step 3: Read direct child elements
name = root.findtext("name", default="")
hobby = root.findtext("hobby", default="")
print("Name:", name)
print("Hobby:", hobby)

# Step 4: Read nested child elements (<movie> -> <title>, <link>)
movie_element = root.find("movie")
if movie_element is not None:
    movie_title = movie_element.findtext("title", default="")
    movie_link = movie_element.findtext("link", default="")
    print("Movie:", movie_title)
    print("Movie Link:", movie_link)

# Step 5: Read nested elements directly using path syntax
music_title = root.findtext("music/title", default="")
music_link = root.findtext("music/link", default="")
print("Music:", music_title)
print("Music Link:", music_link)
