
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
from langchain_community.tools import DuckDuckGoSearchRun
from tools.python_repl import python_repl

gatherer_tools = [
    DuckDuckGoSearchRun(),
    ScrapeWebsiteTool(),
    FileReadTool(),
    PDFSearchTool(), 
    CSVSearchTool(),
    JSONSearchTool(),
    DirectoryReadTool(),
    DirectorySearchTool(),      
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
