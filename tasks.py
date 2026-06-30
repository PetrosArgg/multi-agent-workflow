
from crewai import Task
from crewai import Agent


def create_tasks(goal: str, agents: tuple[Agent, Agent, Agent]) -> list[Task]:
    gatherer, processor, executor = agents
    gather_task = Task(
        description=(
            f"Your objective: {goal}\n\n"
            "Collect ALL information needed to fully address this objective. "
            "Use web search to find current, relevant material. "
            "Scrape specific pages when a URL looks promising. "
            "Read any local files (PDFs, CSVs, JSONs, text files) that are "
            "relevant. Scan the local directory if you need to discover what "
            "files are available.\n\n"
            "Return a thorough, well-organised summary of EVERYTHING you found. "
            "Include source URLs, file names, and key data points. "
            "Do NOT interpret or analyse the data yet — that is the next "
            "agent's job."
        ),
        expected_output=(
            "A comprehensive, structured summary of all gathered information. "
            "Sections should be clearly labelled. Sources must be cited. "
            "Raw data (tables, code snippets, statistics) should be included "
            "verbatim where relevant."
        ),
        agent=gatherer,
    )
    process_task = Task(
        description=(
            f"Your objective: {goal}\n\n"
            "You have received a detailed information dump from the Gatherer. "
            "Your job is to analyse, transform, and distil it into a "
            "structured result that directly addresses the objective.\n\n"
            "Guidelines:\n"
            "- Identify the most important insights and discard noise.\n"
            "- Write and execute Python code for any calculations, data "
            "  transformations, or visualisations required.\n"
            "- Save intermediate scripts or data to output/ if they will be "
            "  needed by the Output Specialist.\n"
            "- Document your reasoning clearly so the next agent understands "
            "  what you did and why.\n\n"
            "Produce a clean, structured result ready to be formatted into the "
            "final deliverable."
        ),
        expected_output=(
            "A structured analytical result that directly answers the goal. "
            "Must include: key findings, supporting evidence, any computed "
            "values or code outputs, and a clear narrative linking everything "
            "together. Intermediate files saved to output/ should be listed."
        ),
        agent=processor,
        context=[gather_task],
    )

    execute_task = Task(
        description=(
            f"Your objective: {goal}\n\n"
            "You have received the fully processed analysis. Your job is to "
            "format it into a polished, final deliverable and save it.\n\n"
            "Guidelines:\n"
            "- Choose the most appropriate output format for the goal "
            "  (usually Markdown, but could be .py, .csv, .json, etc.).\n"
            "- Default output path: output/result.md\n"
            "- Structure the document with clear headings, bullet points, "
            "  tables, and code blocks as appropriate.\n"
            "- Include a brief executive summary at the top.\n"
            "- Make it immediately useful — someone should be able to read "
            "  this without any additional context.\n"
            "- Run any final scripts if an executable artefact is required."
        ),
        expected_output=(
            "A confirmation that the final output file has been written to "
            "output/result.md (or another appropriate path). "
            "The file must contain: an executive summary, full structured "
            "content addressing the goal, and any supporting data or code."
        ),
        agent=executor,
        context=[gather_task, process_task],
        output_file="output/result.md",
    )

    return [gather_task, process_task, execute_task]
