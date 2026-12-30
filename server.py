from pathlib import Path
from mcp.server import MCPServer

mcp = MCPServer("AI File Management Server")

# Project folder
ROOT = Path(__file__).resolve().parent


def safe_path(path: str):
    target = (ROOT / path).resolve()

    try:
        target.relative_to(ROOT)
    except ValueError:
        raise ValueError("Access denied: Outside project folder!")

    return target


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def list_files(directory: str = ".") -> list[str]:
    """List files inside the project folder."""
    folder = safe_path(directory)

    if not folder.is_dir():
        raise ValueError("Directory not found")

    return [
        item.name
        for item in folder.iterdir()
        if item.name not in {".venv", ".git"}
    ]


@mcp.tool()
def read_file(path: str) -> str:
    """Read a text file inside the project folder."""
    file_path = safe_path(path)

    if not file_path.is_file():
        raise ValueError("File not found")

    if file_path.stat().st_size > 1_000_000:
        raise ValueError("File is too large to read")

    return file_path.read_text(encoding="utf-8")


# Pending changes waiting for approval
pending_changes = {}


@mcp.tool()
def propose_create_file(path: str, content: str) -> str:
    """Propose creating a new file. Does not create it yet."""

    file_path = safe_path(path)

    if ".git" in file_path.parts or ".venv" in file_path.parts:
        raise ValueError("Protected directory!")

    if file_path.exists():
        raise ValueError("File already exists!")

    if not file_path.parent.is_dir():
        raise ValueError("Parent directory does not exist!")

    import uuid
    change_id = str(uuid.uuid4())[:8]

    pending_changes[change_id] = {
        "action": "create",
        "path": str(file_path),
        "content": content
    }

    return f"Approval required. Change ID: {change_id}"


@mcp.tool()
def propose_write_file(path: str, content: str) -> str:
    """Propose editing an existing file. Does not edit it yet."""

    file_path = safe_path(path)

    if ".git" in file_path.parts or ".venv" in file_path.parts:
        raise ValueError("Protected directory!")

    if not file_path.is_file():
        raise ValueError("File does not exist!")

    import uuid
    change_id = str(uuid.uuid4())[:8]

    pending_changes[change_id] = {
        "action": "write",
        "path": str(file_path),
        "content": content
    }

    return f"Approval required. Change ID: {change_id}"


@mcp.tool()
def approve_change(change_id: str) -> str:
    """Approve and execute a pending file change."""

    if change_id not in pending_changes:
        raise ValueError("Invalid Change ID!")

    change = pending_changes[change_id]
    file_path = safe_path(change["path"])

    if change["action"] == "create":
        if file_path.exists():
            raise ValueError("File already exists. Cannot overwrite!")

    elif change["action"] == "write":
        if not file_path.is_file():
            raise ValueError("Target file no longer exists!")

    file_path.write_text(change["content"], encoding="utf-8")

    del pending_changes[change_id]

    return f"Approved! File {file_path.name} updated successfully."


@mcp.tool()
def reject_change(change_id: str) -> str:
    """Reject a pending file change."""

    if change_id not in pending_changes:
        raise ValueError("Invalid Change ID!")

    del pending_changes[change_id]

    return "Change rejected successfully."
if __name__ == "__main__":
    mcp.run()