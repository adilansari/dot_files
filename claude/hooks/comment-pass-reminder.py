#!/usr/bin/env python3
"""Stop hook: nudge a comment pass, but only when code was actually edited this
turn. Keeps CLAUDE.md's comment rule from being forgotten without firing on
conversation- or docs-only turns.
"""
import json
import os
import sys

CODE_EXTS = {
    ".go", ".py", ".ts", ".tsx", ".js", ".jsx", ".rs", ".java", ".kt", ".kts",
    ".c", ".cc", ".cpp", ".cxx", ".h", ".hpp", ".hh", ".cs", ".rb", ".php",
    ".swift", ".scala", ".m", ".mm", ".proto", ".sql", ".sh", ".bash", ".zsh",
    ".lua", ".ex", ".exs", ".clj", ".erl",
}
EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}

REMINDER = (
    "Comment pass (per ~/.claude/CLAUDE.md): you edited code this turn. Before "
    "finishing, re-read every comment you added and delete restatements, godoc "
    "on small/private/test helpers, forward-references, inline provenance or "
    "design-doc essays, and anything over 1-2 lines. If every comment already "
    "earns its place, say so in one line and stop."
)


def is_real_user_turn(entry):
    # Tool results are also recorded as type "user"; a real prompt carries text.
    if entry.get("type") != "user":
        return False
    content = entry.get("message", {}).get("content")
    if isinstance(content, str):
        return True
    if isinstance(content, list):
        return any(isinstance(b, dict) and b.get("type") == "text" for b in content)
    return False


def edited_code_since_last_user(transcript_path):
    try:
        with open(transcript_path) as f:
            lines = f.readlines()
    except OSError:
        return False

    for line in reversed(lines):
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue

        if is_real_user_turn(entry):
            return False  # reached this turn's boundary, no code edit found

        if entry.get("type") == "assistant":
            for block in entry.get("message", {}).get("content", []):
                if not isinstance(block, dict) or block.get("type") != "tool_use":
                    continue
                if block.get("name") not in EDIT_TOOLS:
                    continue
                path = (block.get("input") or {}).get("file_path", "")
                if os.path.splitext(path)[1].lower() in CODE_EXTS:
                    return True
    return False


def main():
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    if data.get("stop_hook_active"):
        sys.exit(0)  # already reminded this turn; don't loop

    transcript = data.get("transcript_path", "")
    if transcript and edited_code_since_last_user(transcript):
        print(json.dumps({"decision": "block", "reason": REMINDER}))
    sys.exit(0)


if __name__ == "__main__":
    main()
