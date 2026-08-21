from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Local File Server")

DATA_PATH = Path(r"C:\Python\McpLangchain\Data")

@mcp.tool()
def list_files() -> list[str]:
    """List all markdown files available in the knowledge directory."""

    return [
        str(file.relative_to(DATA_PATH))
        for file in DATA_PATH.rglob("*.md")
    ]


@mcp.tool()
def read_file(filename: str) -> str:
    """Read a markdown file from the knowledge directory."""

    file_path = DATA_PATH / filename

    if not file_path.exists():
        return f"File not found: {filename}"

    return file_path.read_text(encoding="utf-8")


@mcp.tool()
def search_files(query: str) -> list[str]:
    """Search markdown files for a text query and return matching files."""

    results = []

    for file in DATA_PATH.rglob("*.md"):
        content = file.read_text(encoding="utf-8")

        if query.lower() in content.lower():
            results.append(str(file.relative_to(DATA_PATH)))

    return results


if __name__ == "__main__":
    mcp.run()