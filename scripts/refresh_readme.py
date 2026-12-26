import json
import os
import urllib.request
from pathlib import Path


REPOSITORY = os.environ["GITHUB_REPOSITORY"]
README = Path("README.md")


def github_json(url):
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "footag-docs-refresh",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


repository = github_json(f"https://api.github.com/repos/{REPOSITORY}")
description = repository.get("description") or "No description provided."
license_name = (repository.get("license") or {}).get("name") or "Not specified"

content = (
    f"# {repository['name']}\n\n"
    f"{description}\n\n"
    "## Repository metadata\n\n"
    f"- **Visibility:** {repository['visibility']}\n"
    f"- **Default branch:** `{repository['default_branch']}`\n"
    f"- **License:** {license_name}\n"
)

if README.read_text() != content:
    README.write_text(content)
