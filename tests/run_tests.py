"""Run every case in tests/cases through Claude Code with SKILL.md installed in a fresh project.

Each case is sent exactly as a user would paste it, with no mention of the skill, so the run also
shows whether the tool decided to load the skill from its description. Results go to
tests/outputs/<run-name>/.

Usage:  python tests/run_tests.py v1          (needs the `claude` CLI, logged in)
"""
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SKILL = os.path.join(REPO, "SKILL.md")
RUN = sys.argv[1] if len(sys.argv) > 1 else "latest"
OUT = os.path.join(HERE, "outputs", RUN)
CLAUDE = shutil.which("claude") or "claude"
MODEL = os.environ.get("SKILL_TEST_MODEL", "claude-opus-5-5")
BASE = os.environ.get("SKILL_TEST_DIR") or tempfile.gettempdir()
ENV = {k: v for k, v in os.environ.items() if not k.upper().startswith(("CLAUDE", "ANTHROPIC"))}


def run_case(path):
    name = os.path.splitext(os.path.basename(path))[0]
    with open(path, encoding="utf-8") as f:
        text = f.read()
    project = tempfile.mkdtemp(prefix="skilltest-", dir=BASE)
    skill_dir = os.path.join(project, ".claude", "skills", "qa-feedback-writer")
    os.makedirs(skill_dir)
    shutil.copy(SKILL, skill_dir)
    cmd = [CLAUDE, "-p", "--output-format", "stream-json", "--verbose", "--model", MODEL,
           "--tools", "Skill", "--allowedTools", "Skill", "--max-turns", "4", "--strict-mcp-config"]
    p = subprocess.run(cmd, input=text, capture_output=True, text=True, encoding="utf-8",
                       env=ENV, cwd=project, timeout=600)
    loaded, result = False, ""
    for line in p.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "assistant":
            for block in ev.get("message", {}).get("content", []):
                if block.get("type") == "tool_use" and block.get("name") == "Skill":
                    loaded = loaded or "qa-feedback-writer" in json.dumps(block.get("input", {}))
        if ev.get("type") == "result":
            result = ev.get("result") or ""
    shutil.rmtree(project, ignore_errors=True)
    with open(os.path.join(OUT, name + ".md"), "w", encoding="utf-8") as f:
        f.write(f"<!-- case: {name} | skill loaded: {'yes' if loaded else 'NO'} -->\n\n{result}\n")
    return name, loaded, len(result), p.returncode


def main():
    os.makedirs(OUT, exist_ok=True)
    cases = sorted(glob.glob(os.path.join(HERE, "cases", "*.txt")))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for name, loaded, size, code in pool.map(run_case, cases):
            print(f"{name}: skill loaded={'yes' if loaded else 'NO'}  {size} chars  exit={code}")


if __name__ == "__main__":
    main()
