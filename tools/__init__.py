
from crewai_tools import (
    ScrapeWebsiteTool,
    FileReadTool,
    FileWriterTool,
    PDFSearchTool,
    CSVSearchTool,
    JSONSearchTool,
    DirectoryReadTool,
    DirectorySearchTool,
)
from tools.search_tool import duckduckgo_search
from tools.python_repl import python_repl

gatherer_tools = [
    duckduckgo_search,
    ScrapeWebsiteTool(),
    FileReadTool(),
    DirectoryReadTool(),
]

processor_tools = [
    python_repl,
    FileReadTool(),
    FileWriterTool(),
]

executor_tools = [
    FileWriterTool(),
    python_repl,
]
