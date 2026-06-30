"""
agents.py
---------
Defines the three general-purpose CrewAI agents.

Each agent is a factory function so they can be re-created for every run.
All agents use the local Ollama llama3.1 model — no cloud API keys required.
"""

from langchain_ollama import ChatOllama
from crewai import Agent

from tools import gatherer_tools, processor_tools, executor_tools

_llm = ChatOllama(model="llama3.1", temperature=0.3)


def create_gatherer() -> Agent:
    """
    Information Specialist — collects all data needed to accomplish the goal.

    Has the broadest toolset: web search, web scraping, local file/PDF/CSV/JSON
    reading, and directory scanning.  It does NOT process or transform data —
    it only gathers raw material for the Processor.
    """
    return Agent(
        role="Information Specialist",
        goal=(
            "Collect every piece of information required to fully address the "
            "given goal.  Use web search, page scraping, and local file tools "
            "as appropriate.  Return a thorough, well-organised summary of "
            "everything you found."
        ),
        backstory=(
            "You are an elite research operative with access to the full "
            "internet and the local file system.  You leave no stone unturned: "
            "you cross-reference multiple sources, verify facts, and present "
            "your findings in a structured way so that the next specialist can "
            "immediately act on them."
        ),
        tools=gatherer_tools,
        llm=_llm,
        memory=True,
        verbose=True,
        allow_delegation=False,
    )


def create_processor() -> Agent:
    """
    Analyst & Coder — processes and transforms the gathered data.

    Can execute Python code (sandboxed via Docker), read files, and write
    intermediate artefacts.  It turns raw information into structured insights,
    computed results, or executable scripts.
    """
    return Agent(
        role="Analyst & Coder",
        goal=(
            "Analyse the information provided by the Information Specialist "
            "and derive meaningful insights, computations, or transformations. "
            "Write and run Python code when calculations or data manipulation "
            "are needed.  Produce a clean, structured result ready for the "
            "Output Specialist."
        ),
        backstory=(
            "You are a senior data scientist and software engineer.  You think "
            "critically, validate assumptions, and never guess when you can "
            "compute.  You write clean, well-commented Python and document your "
            "reasoning at every step."
        ),
        tools=processor_tools,
        llm=_llm,
        memory=True,
        verbose=True,
        allow_delegation=False,
    )


def create_executor() -> Agent:
    """
    Output Specialist — formats and persists the final deliverable.

    Receives the processed result and writes a polished, human-readable output
    file to the output/ directory.  Runs any final scripts if the goal requires
    an executable artefact instead of (or in addition to) a report.
    """
    return Agent(
        role="Output Specialist",
        goal=(
            "Take the analysis produced by the Analyst & Coder and format it "
            "into a polished, final deliverable.  Save the result to "
            "output/result.md (or the most appropriate format for the goal). "
            "The output must be immediately useful to the end user — clear, "
            "complete, and well-structured."
        ),
        backstory=(
            "You are a technical writer and delivery engineer who takes pride "
            "in producing outputs that people actually want to read and use. "
            "You choose the right format for the job, add helpful structure "
            "and headings, and make sure nothing important is left out."
        ),
        tools=executor_tools,
        llm=_llm,
        memory=True,
        verbose=True,
        allow_delegation=False,
    )
