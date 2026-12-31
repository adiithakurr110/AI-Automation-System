import json
import urllib.request
import urllib.error
from pathlib import Path

AGENT_NAME = "GPT Agent"
MODEL = "openrouter/free"

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def get_api_key():
    env_file = PROJECT_ROOT / ".env"

    if not env_file.exists():
        raise RuntimeError(".env file not found!")

    for line in env_file.read_text(encoding="utf-8").splitlines():
        if line.startswith("OPENROUTER_API_KEY="):
            key = line.split("=", 1)[1].strip()

            if not key:
                raise RuntimeError("API key is empty!")

            return key

    raise RuntimeError("API key not found in .env!")


def get_agent_info():
    return {
        "name": AGENT_NAME,
        "model": MODEL
    }


def process_task(task):
    print("[GPT] Connecting to OpenRouter Free Model...")

    try:
        api_key = get_api_key()

        data = {
            "model": MODEL,
            "messages": [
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

        choices = result.get("choices", [])

        if not choices:
            return "ERROR: No choices returned: " + json.dumps(result)

        message = choices[0].get("message", {})
        content = message.get("content")

        if not content:
            return (
                "ERROR: GPT returned empty content.\n"
                + json.dumps(result, indent=2)
            )

        return content

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        return f"GPT API Error: HTTP {error.code}\nDetails: {details}"

    except Exception as error:
        return f"GPT Agent Error: {error}"


if __name__ == "__main__":
    print(process_task("Explain Python in 3 simple points."))