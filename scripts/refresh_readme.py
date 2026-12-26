import os
from pathlib import Path


REPOSITORY = os.environ["GITHUB_REPOSITORY"]
DEFAULT_BRANCH = os.environ.get("GITHUB_REF_NAME", "main")
README = Path("README.md")

repository_name = REPOSITORY.rsplit("/", 1)[-1]
content = (
    f"# {repository_name}\n\n"
    "## Repository metadata\n\n"
    "- **Visibility:** public\n"
    f"- **Default branch:** `{DEFAULT_BRANCH}`\n"
)

if not README.exists() or README.read_text() != content:
    README.write_text(content)
