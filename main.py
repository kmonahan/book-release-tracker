import re
import time

import requests
from bs4 import BeautifulSoup

# Get the main page
r = requests.get("https://locusmag.com/category/newtitlesbestsellers/new-books/", headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"
})
r.raise_for_status()
soup = BeautifulSoup(r.text, "html.parser")
posts = soup.css.select("h2.entry-title > a")
links = [post.get('href') for post in posts]
# TODO: Filter to only posts that haven't been viewed yet
for link in links[:2]:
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
        print(f"Author: {match.group(1)}")
        print(f"Title: {match.group(2)}")
        # TODO: Flip author's name around
        # TODO: Check for match in followed authors list
        # TODO: Add matching book to list in format `Title by Author`
    # TODO: Log post so we don't keep processing it
