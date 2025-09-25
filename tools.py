from langchain_core.tools import tool
import feedparser

@tool
def get_weather(location: str) -> str:
    """Get the current weather for a given location."""
    fake_data = {
        "Dubai": "Sunny, 38°C",
        "New York": "Cloudy, 22°C",
        "London": "Rainy, 16°C"
    }
    return fake_data.get(location, f"No weather data for {location}")

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@tool
def reverse_text(text: str) -> str:
    """Reverse the given text string."""
    return text[::-1]

# -------------------------
# New Tool: BleepingComputer RSS
# -------------------------
@tool
def get_bleepingcomputer_feeds() -> str:
    """
    Returns the latest 5 news feeds from BleepingComputer.
    """
    feed_url = "https://www.bleepingcomputer.com/feed/"
    feed = feedparser.parse(feed_url)
    entries = feed.entries[:5]  # latest 5
    results = []
    for e in entries:
        title = e.get("title", "")
        link = e.get("link", "")
        published = e.get("published", "")
        results.append(f"- {title} ({published})\n  {link}")
    return "\n".join(results)

# 🔹 Central registry (tool name → function)
TOOLS = {
    "get_weather": get_weather,
    "add_numbers": add_numbers,
    "reverse_text": reverse_text,
    "get_bleepingcomputer_feeds": get_bleepingcomputer_feeds,
}



