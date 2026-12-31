import json
import urllib.request
import urllib.error
from pathlib import Path

AGENT_NAME = "Claude Agent"
MODEL = "openrouter/free"

ROLE = """
You are the code analysis and review agent.

Your responsibilities:
1. Analyze Python and Java code.
2. Find bugs and logical errors.
3. Suggest code improvements.
4. Review security issues.
5. Check code quality.

Give clear, practical and accurate answers.
"""

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def get_api_key():
    env_file = PROJECT_ROOT / ".env"

    if not env_file.exists():
        raise RuntimeError(".env file not found!")

    for line in env_file.read_text(encoding="utf-8").splitlines():
        if line.startswith("OPENROUTER_API_KEY="):
            key = line.split("=", 1)[1].strip()

            if key:
                return key

    raise RuntimeError("API key not found in .env!")


def get_agent_info():
    return {
        "name": AGENT_NAME,
        "model": MODEL,
        "role": ROLE
    }


def process_task(task):
    print("[Claude] Connecting to OpenRouter Free Model...")

    try:
        api_key = get_api_key()

        data = {
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": ROLE
                },
                {
                    "role": "user",
                    "content": task
                }
            ]
        }

        request = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=json.dumps(data).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            method="POST"
        )

        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["choices"][0]["message"]["content"]

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        return f"Claude API Error: HTTP {error.code}\nDetails: {details}"

    except Exception as error:
        return f"Claude Agent Error: {error}"


if __name__ == "__main__":
    print(process_task("Review this Python code: print('Hello World')")) 