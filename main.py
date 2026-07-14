import sys
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

from crewai import Crew, Process
from agents import create_gatherer, create_processor, create_executor
from tasks import create_tasks


def main() -> None:
    if len(sys.argv) > 1:
        goal = " ".join(sys.argv[1:])
    else:
        print("\n Multi-Agent Workflow  |  Powered by CrewAI + Ollama (llama3.1)\n")
        goal = input("Enter your goal: ").strip()
        if not goal:
            print("No goal provided. Exiting.")
            sys.exit(1)

    print(f"\n{'='*60}")
    print(f"  Goal: {goal}")
    print(f"{'='*60}\n")

    Path("output").mkdir(exist_ok=True)

    gatherer  = create_gatherer()
    processor = create_processor()
    executor  = create_executor()
    tasks = create_tasks(goal=goal, agents=(gatherer, processor, executor))

    crew = Crew(
        agents=[gatherer, processor, executor],
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
        memory=False,
    )

    result = crew.kickoff()

    print(f"\n{'='*60}")
    print("  Crew finished!")
    print(f"{'='*60}")

    output_path = Path("output/result.md")
    if output_path.exists():
        print(f"\n  Output saved to: {output_path.resolve()}\n")
    else:
        print("\n  output/result.md was not created — check agent logs above.\n")

    print("--- Final Result ---")
    print(result)


if __name__ == "__main__":
    main()