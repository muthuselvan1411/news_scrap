import feedparser

def fetch_google_news():

    feed = feedparser.parse(
        "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en"
    )

    articles = []

    for entry in feed.entries:

        articles.append({
            "title": entry.title,
            "url": entry.link,
            "source": "Google News",
            "content": "",
            "published_at": entry.published
        })

    return articles