#!/usr/bin/env python3
"""Checks the Launch Kit skills and repository. Standard library only, no network.

Usage: python tests/check_skills.py
Exit code 0 when everything passes, 1 otherwise.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = [
    "launch-check", "rotate-keys", "privacy-policy", "terms-and-refunds",
    "error-tracking", "launch-day", "landing-copy", "store-listing",
    "launch-post", "feedback-loop", "first-week",
]
LEGAL_SKILLS = ["privacy-policy", "terms-and-refunds"]
DRAFT_NOTE = "Draft, not legal advice."
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".claude"}
MAX_DESCRIPTION = 1024

# Each pattern needs a long random-looking body, so a bare prefix such as
# "starts with sk_live_" does not match.
KEY_PATTERNS = {
    "Stripe secret key": r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}",
    "Webhook signing secret": r"\bwhsec_[A-Za-z0-9]{24,}",
    "OpenAI or Anthropic key": r"\bsk-[A-Za-z0-9_-]{20,}",
    "AWS access key id": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "GitHub token": r"\bgh[pousr]_[A-Za-z0-9]{36,}",
    "GitHub fine-grained token": r"\bgithub_pat_[A-Za-z0-9_]{50,}",
    "Google API key": r"\bAIza[0-9A-Za-z_-]{35}",
    "Resend key": r"\bre_[A-Za-z0-9]{6,}_[A-Za-z0-9]{16,}",
    "Supabase secret key": r"\bsb_secret_[A-Za-z0-9_-]{20,}",
    "SendGrid key": r"\bSG\.[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{30,}",
    "Slack token": r"\bxox[abprs]-[A-Za-z0-9-]{20,}",
    "Groq key": r"\bgsk_[A-Za-z0-9]{40,}",
    "Hugging Face token": r"\bhf_[A-Za-z0-9]{30,}",
    "npm token": r"\bnpm_[A-Za-z0-9]{36}",
    "Twilio API key": r"\bSK[0-9a-f]{32}\b",
    "JSON web token": r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}",
    "Private key block": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
}
COMPILED = {name: re.compile(rx) for name, rx in KEY_PATTERNS.items()}
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]")


def find_keys(text):
    """Returns (line number, kind) pairs. Never returns the matched text."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in COMPILED.items():
            if pattern.search(line):
                hits.append((number, kind))
    return hits


def self_test():
    """Fake keys are joined at run time so this file holds none."""
    body = "a1B2" * 12
    samples = [
        "sk_" + "live_" + body,
        "sk-" + "ant-" + body,
        "AK" + "IA" + "ABCD1234" * 2,
        "gh" + "p_" + body,
        "-----BEGIN " + "PRIVATE KEY-----",
    ]
    errors = [
        "self-test: sample %d was not detected" % index
        for index, sample in enumerate(samples)
        if not find_keys(sample)
    ]
    if find_keys("Stripe keys start with sk_live_ and OpenAI keys with sk-"):
        errors.append("self-test: a bare prefix was reported as a key")
    return errors


def parse_frontmatter(text):
    """Reads simple one-line "key: value" frontmatter."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            fields = {}
            for line in lines[1:end]:
                match = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
                if not match:
                    return None, text
                fields[match.group(1)] = match.group(2).strip()
            return fields, "\n".join(lines[end + 1:])
    return None, text


def section(body, title):
    """Text under "## title", up to the next "## " outside a code block."""
    collected, inside, fenced = [], False, False
    for line in body.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            inside = line[3:].strip() == title
            continue
        if inside:
            collected.append(line)
    return "\n".join(collected)


def check_skill(name):
    path = ROOT / "skills" / name / "SKILL.md"
    if not path.is_file():
        return ["%s: SKILL.md is missing" % name]
    text = path.read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)
    if fields is None:
        return ["%s: frontmatter is missing or not one 'key: value' per line" % name]
    errors = []
    if fields.get("name") != name:
        errors.append("%s: frontmatter name must equal the folder name" % name)
    description = fields.get("description", "")
    if not description:
        errors.append("%s: description is missing" % name)
    if len(description) >= MAX_DESCRIPTION:
        errors.append("%s: description is %d characters, limit is under %d"
                      % (name, len(description), MAX_DESCRIPTION))
    if description and "Use " not in description:
        errors.append("%s: description should say when to use the skill" % name)
    if ": " in description:
        errors.append("%s: ': ' in the description breaks YAML parsing" % name)
    numbers = [int(n) for n in re.findall(r"(?m)^(\d+)\. ", section(body, "Steps"))]
    if len(numbers) < 3 or numbers != list(range(1, len(numbers) + 1)):
        errors.append("%s: needs '## Steps' numbered 1, 2, 3 and so on" % name)
    if "```" not in section(body, "Example output"):
        errors.append("%s: needs '## Example output' with a code block" % name)
    if not section(body, "Safety").strip():
        errors.append("%s: needs a '## Safety' section" % name)
    if name in LEGAL_SKILLS and DRAFT_NOTE not in text:
        errors.append("%s: legal skill must contain '%s'" % (name, DRAFT_NOTE))
    return errors


def repo_files():
    for path in sorted(ROOT.rglob("*")):
        if path.is_file() and not SKIP_DIRS & set(path.relative_to(ROOT).parts):
            yield path


def check_files():
    errors = []
    for path in repo_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        where = path.relative_to(ROOT).as_posix()
        for line, kind in find_keys(text):
            errors.append("%s:%d: looks like a real %s" % (where, line, kind))
        if path.suffix == ".md" and EMOJI.search(text):
            errors.append("%s: contains an emoji" % where)
    return errors


def check_manifests():
    errors = []
    loaded = {}
    for filename in ("plugin.json", "marketplace.json"):
        try:
            loaded[filename] = json.loads(
                (ROOT / ".claude-plugin" / filename).read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            errors.append(".claude-plugin/%s: %s" % (filename, error))
    if not errors:
        plugin = loaded["plugin.json"].get("name")
        if plugin != "launch-kit":
            errors.append("plugin.json name must be launch-kit")
        entries = loaded["marketplace.json"].get("plugins", [])
        if not plugin or plugin not in [entry.get("name") for entry in entries]:
            errors.append("marketplace.json must list the plugin from plugin.json")
    return errors


def main():
    errors = self_test() + check_manifests()
    found = sorted(p.name for p in (ROOT / "skills").glob("*") if p.is_dir())
    if found != sorted(SKILLS):
        errors.append("skills/ must hold exactly these folders: %s" % ", ".join(SKILLS))
    for name in SKILLS:
        errors += check_skill(name)
    errors += check_files()
    for error in errors:
        print("FAIL " + error.encode("ascii", "replace").decode("ascii"))
    if errors:
        print("%d problem(s)" % len(errors))
        return 1
    print("OK: %d skills, %d files checked" % (len(SKILLS), len(list(repo_files()))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
