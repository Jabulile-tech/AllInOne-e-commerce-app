import requests
import xml.etree.ElementTree as ET

_USER_AGENT = "web:ALLINOne:v1.0 (by /u/Jabu_4330)"
_ATOM_NS = "http://www.w3.org/2005/Atom"

# Reddit's .json endpoints (e.g. /r/django/hot.json) now return HTTP 403
# for all anonymous requests — OAuth is required since their 2023 API changes.
# The public Atom RSS feed (reddit.com/r/<sub>.rss) remains accessible without
# credentials and returns the same post data in XML format.  We fetch it,
# parse the XML, and convert each entry into the same dict structure that a
# JSON response would have produced.
_RSS_URL = "https://www.reddit.com/r/{subreddit}.rss"


def _build_request_url(subreddit: str) -> str:
    """Return the RSS feed URL for a given subreddit."""
    return _RSS_URL.format(subreddit=subreddit)


def fetch_subreddit_posts(subreddit: str, limit: int = 25) -> list[dict]:
    """
    Fetch hot posts from a public subreddit.

    Builds the request URL, sends a GET request with the required User-Agent
    header, and parses the response into a list of post dicts.

    Each dict contains:
        title       – post title
        author      – username (without /u/ prefix)
        url         – full URL to the Reddit post

    Returns an empty list if the request fails or the feed is malformed.
    """
    url = _build_request_url(subreddit)
    headers = {"User-Agent": _USER_AGENT}

    try:
        response = requests.get(url, headers=headers, timeout=8)
        response.raise_for_status()

        root = ET.fromstring(response.content)
        entries = root.findall(f"{{{_ATOM_NS}}}entry")

        posts = []
        for entry in entries[:limit]:
            title_el = entry.find(f"{{{_ATOM_NS}}}title")
            author_el = entry.find(f"{{{_ATOM_NS}}}author/{{{_ATOM_NS}}}name")
            link_el = entry.find(f"{{{_ATOM_NS}}}link")

            title = title_el.text if title_el is not None else ""
            author = author_el.text if author_el is not None else ""
            post_url = link_el.get("href", "") if link_el is not None else ""

            if author.startswith("/u/"):
                author = author[3:]

            posts.append({
                "title": title,
                "author": author,
                "url": post_url,
            })

        return posts

    except (requests.RequestException, ET.ParseError):
        return []
