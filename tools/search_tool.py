"""
tools/search_tool.py
--------------------
A DuckDuckGo web search tool built with CrewAI's @tool decorator.

Uses the `duckduckgo_search` package directly (already installed via
`duckduckgo-search`) — bypasses langchain_community's DDG wrapper which
requires the separate `ddgs` package.
"""

from crewai.tools import tool
from duckduckgo_search import DDGS


@tool("DuckDuckGo Web Search")
def duckduckgo_search(query: str, max_results: int = 8) -> str:
    """
    Search the web using DuckDuckGo and return a summary of the top results.

    Use this tool to find current information, news, documentation, or any
    publicly available web content. No API key required.

    Args:
        query:       The search query string.
        max_results: Maximum number of results to return (default 8).

    Returns:
        A formatted string with titles, URLs, and snippets for each result.
    """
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
