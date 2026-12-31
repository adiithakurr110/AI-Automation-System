import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from agents.gpt_agent import process_task as gpt_task
from agents.claude_agent import process_task as claude_task
from agents.gemini_agent import process_task as gemini_task


def main():
    print("=" * 45)
    print("       AI MULTI-AGENT ORCHESTRATOR")
    print("=" * 45)

    task = input("\nEnter your task: ")

    print("\n--- GPT Agent ---")
    print(gpt_task(task))

    print("\n--- Claude Agent ---")
    print(claude_task(task))

    print("\n--- Gemini Agent ---")
    print(gemini_task(task))

    print("\nAll three agents received the task!")


if __name__ == "__main__":
    main()