#!/usr/bin/env python3
"""Offline, secret-safe developer environment diagnostics."""
from __future__ import annotations

import importlib.util
import os
import platform
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    print("Python:", platform.python_version())
    print("Repository:", root.name)
    print("OpenAI SDK installed:", importlib.util.find_spec("openai") is not None)
    print("Flask installed:", importlib.util.find_spec("flask") is not None)
    print("OPENAI_API_KEY present:", bool(os.environ.get("OPENAI_API_KEY")))
    print("AGENTS.md present:", (root / "AGENTS.md").is_file())
    print("Docs MCP config present:", (root / ".codex" / "config.toml").is_file())
    # Intentionally do not print values or attempt network requests.
    return 0


if __name__ == "__main__":
    sys.exit(main())
