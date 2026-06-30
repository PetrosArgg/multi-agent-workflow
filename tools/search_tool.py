from crewai.tools import tool
from duckduckgo_search import DDGS


@tool("DuckDuckGo Web Search")
def duckduckgo_search(query: str, max_results: int = 8) -> str:
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))

        if not results:
            return f"No results found for: {query}"

        formatted = []
        for i, r in enumerate(results, 1):
            formatted.append(
                f"[{i}] {r.get('title', 'No title')}\n"
                f"    URL: {r.get('href', 'N/A')}\n"
                f"    {r.get('body', 'No snippet available')}"
            )
        return "\n\n".join(formatted)

    except Exception as e:
        return f"Search failed: {e}"
