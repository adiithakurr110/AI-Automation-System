import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from agents.gpt_agent import process_task as gpt_task
from agents.claude_agent import process_task as claude_task
from agents.gemini_agent import process_task as gemini_task


def coordinate_task(task):

    print("\n" + "=" * 55)
    print("          AI MULTI-AGENT COORDINATOR")
    print("=" * 55)

    # STEP 1: GPT Planning
    print("\n[1] GPT AGENT - PLANNING")

    plan = gpt_task(
        "Create a detailed step-by-step implementation plan for: " + task
    )

    print(plan)

    # STEP 2: Gemini Research
    print("\n[2] GEMINI AGENT - RESEARCH")

    research = gemini_task(
        "Research the best approach for this task: " + task
    )

    print(research)

    # STEP 3: GPT Code Generation
    print("\n[3] GPT AGENT - CODE GENERATION")

    code = gpt_task(
        "Generate complete working Python code for this task.\n\n"
        "Task:\n" + task +
        "\n\nImplementation Plan:\n" + str(plan) +
        "\n\nResearch:\n" + str(research) +
        "\n\nReturn complete code with filename. Do not omit code."
    )

    print(code)

    # STEP 4: Claude Code Review
    print("\n[4] CLAUDE AGENT - CODE REVIEW")

    review = claude_task(
        "Review this generated Python code for bugs, security issues "
        "and logical errors. Suggest corrections.\n\n" + str(code)
    )

    print(review)

    print("\n" + "=" * 55)
    print("          ALL AGENTS COMPLETED")
    print("=" * 55)

    return {
        "planning": plan,
        "research": research,
        "generated_code": code,
        "review": review
    }


if __name__ == "__main__":

    task = input("\nEnter your development task: ")

    results = coordinate_task(task)