import re
import time

import requests
from bs4 import BeautifulSoup

# Get the main page
with open("authors_followed.txt", mode='r') as file:
    followed_authors = [line.strip() for line in file]
if not followed_authors:
    print("You must follow some authors first.")
    exit()
r = requests.get("https://locusmag.com/category/newtitlesbestsellers/new-books/", headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"
})
r.raise_for_status()
soup = BeautifulSoup(r.text, "html.parser")
posts = soup.css.select("h2.entry-title > a")
links = [post.get('href') for post in posts]
with open("posts_viewed.txt", mode='r') as file:
    previously_viewed = [line.strip() for line in file]
links = [link for link in links if not link in previously_viewed]
for link in links:
    # 10 second pause between fetches to comply with robots.txt file
    time.sleep(10)
    r = requests.get(link, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"
    })
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    entry = soup.find(name="div", class_="entry-content")
    titles = [tag.parent.text.strip() for tag in entry.find_all("a")]
    title_regex = r'([^:]*+): ([^\(]*+) \(.*\)'
    title_matches = [re.match(title_regex, title, re.VERBOSE) for title in titles]
    title_matches = [title for title in title_matches if title is not None]
    for match in title_matches:
        author_str = match.group(1)
        authors = [name.split(',') for name in author_str.split('&')]
        for name_parts in authors:
            if len(name_parts) == 2:
                lname, fname = name_parts
                author_name = f"{fname.strip()} {lname.strip()}"
            else:
                author_name = " ".join(name_parts).strip()
            if author_name in followed_authors:
                with open("to_read.txt", mode='a') as file:
                    file.write(f"{match.group(2).strip()} by {author_name}\n")
    with open("posts_viewed.txt", "a") as file:
        file.write(link + "\n")