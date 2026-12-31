import subprocess
import shutil

AGENT_NAME = "Gemini Agent"

MODEL = "gemini-4-hydrogen-high"

ROLE = """
You are the research and documentation agent.

Your responsibilities:
1. Research technical topics.
2. Explain complex concepts.
3. Generate project documentation.
4. Suggest suitable technologies.
5. Analyze project requirements.
"""


def get_agent_info():
    return {
        "name": AGENT_NAME,
        "role": ROLE,
        "model": MODEL
    }


def process_task(task):

    print("[Gemini] Connecting to Gemini AI...")

    agy_path = shutil.which("agy")

    if not agy_path:
        agy_path = (
            r"C:\Users\Sunder Singh\AppData\Local\agy\bin\agy.exe"
        )

    prompt = (
        "You are the Gemini research agent. "
        "Analyze the following task and provide a useful response.\n\n"
        "Do not use tools or execute commands. Answer in text only.\n\n"
        + task
    )

    try:
        result = subprocess.run(
            [agy_path, "-p", prompt, "--model", MODEL],
            capture_output=True,
            text=True,
            timeout=180
        )

        if result.returncode != 0:
            return "Gemini Error: " + result.stderr

        return result.stdout.strip() or result.stderr.strip()

    except subprocess.TimeoutExpired:
        return "Gemini Error: Request timed out."

    except Exception as error:
        return f"Gemini Error: {error}"