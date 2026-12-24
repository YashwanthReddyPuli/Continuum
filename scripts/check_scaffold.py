"""Foundation-only checks; not an application test suite."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
required = [
    "README.md", "AGENTS.md", "CONTRIBUTING.md", ".gitignore",
    ".env.example", ".github/pull_request_template.md",
    ".github/workflows/scaffold-check.yml", "apps/web/AGENTS.md",
    "apps/api/AGENTS.md", "packages/intelligence/AGENTS.md",
    "docs/roadmap.md", "docs/architecture.md", "docs/contracts/README.md",
    "docs/linear-setup.md", "docs/decisions/README.md",
    "docs/decisions/TEMPLATE.md", "docs/decisions/micro/TEMPLATE.md",
    "docs/agents/codex.md", "docs/agents/antigravity.md", "data/README.md",
]
errors = [f"Missing: {p}" for p in required if not (root / p).is_file()]
for p in root.glob("docs/decisions/ADR-*.md"):
    for marker in ("Status:", "Chosen option:", "Alternatives:", "Tradeoffs:", "Validation:"):
        if marker not in p.read_text(encoding="utf-8"):
            errors.append(f"{p.name}: missing {marker}")
for p in root.rglob(".env*"):
    if p.name != ".env.example" and p.is_file() and ".git" not in p.parts:
        # Only fail on tracked environment files in CI; local ignored .env is normal.
        import subprocess
        result = subprocess.run(["git", "ls-files", "--error-unmatch", str(p.relative_to(root))],
                                cwd=root, capture_output=True)
        if result.returncode == 0:
            errors.append(f"Tracked credential file: {p.relative_to(root)}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Foundation structure and ADR format passed.")
