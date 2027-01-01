#!/usr/bin/env python3
"""Read-only scan of a codebase for Sri Lanka PDPA audit leads.

Usage: python3 -I pdpa_scan.py PATH [--format md|json] [--max-per-rule N]
Results are leads to confirm by hand, not proof of a violation or of compliance.
Values that look like personal data or secrets are never printed.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "vendor", ".next", "dist", "build", "out", "coverage",
             "__pycache__", ".venv", "venv", ".turbo", ".cache", "storage"}
SKIP_FILES = {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "composer.lock", "bun.lock"}
CODE = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".php", ".py", ".rb", ".go", ".java",
        ".kt", ".cs", ".dart", ".vue", ".svelte"}
MARKUP = {".html", ".htm", ".vue", ".svelte", ".jsx", ".tsx", ".php", ".twig", ".astro"}
SCHEMA = {".prisma", ".sql", ".graphql"}
DATA = {".csv", ".json", ".txt", ".yml", ".yaml", ".md", ".xml"}
MAX_BYTES = 2_000_000
I = re.I

PII = (r"(?:nic(?:_?(?:no|number))?|passport(?:_?\w*)?|date_?of_?birth|dob|birth_?(?:date|day)|phone(?:_?\w*)?|"
       r"mobile(?:_?\w*)?|whats_?app(?:_?\w*)?|e?mail(?:_?address)?|(?:first|last|full)_?name|home_?address|"
       r"bank_?account\w*|latitude|longitude|ip_?address)")
SPECIAL = (r"(?:religion|ethnicity|race|blood_?(?:group|type)|medical\w*|health\w*|allerg\w*|dietary\w*|diagnosis|"
           r"disabilit\w*|biometric\w*|fingerprint\w*|face_?id|caste|sexual\w*|political\w*|criminal\w*|"
           r"child(?:ren)?_?(?:name|age|dob|s)\w*|guardian\w*)")

# id, control, title, file kinds, regex, sensitive (hide the line)
RULES = [
    ("pii-field", "GOV-4/MIN-1", "Personal data field in schema", SCHEMA,
     re.compile(r"^\s*[\"`]?" + PII + r"[\"`]?\s+\w+", I), False),
    ("special-field", "LAW-2", "Possible special category or child data field", SCHEMA | CODE,
     re.compile(r"^\s*[\"'`]?" + SPECIAL + r"[\"'`]?\s*(?:\??\s*[:=]|\s+(?:String|Text|VarChar|Boolean|Json|Int)\b)", I), False),
    ("pii-form", "MIN-1/NOT-2", "Form collects identity or sensitive data", MARKUP,
     re.compile(r"name=[\"'{`]+(?:" + PII + "|" + SPECIAL + r")[\"'}`]", I), False),
    ("file-upload", "SEC-7", "File upload: check for ID scans, private storage, deletion", MARKUP,
     re.compile(r"type=[\"']file[\"']", I), False),
    ("prechecked", "LAW-3", "Checkbox may be pre-ticked", MARKUP,
     re.compile(r"<input(?=[^>]*type=[\"']checkbox[\"'])(?=[^>]*\b(?:checked(?=[\s/>]|$)|defaultChecked(?!=\{false\})))[^>]*>?", I), False),
    ("bundled-consent", "LAW-3", "Agreement by use, or consent bundled with terms", MARKUP | DATA,
     re.compile(r"by (?:using|continuing|browsing|accessing)[^.]{0,60}(?:you (?:agree|consent|accept))", I), False),
    ("tracker", "NOT-6/VEN-3", "Tracker or ad tag: check it waits for choice and is disclosed", CODE | MARKUP,
     re.compile(r"connect\.facebook\.net|fbevents|\bfbq\(|googletagmanager\.com|google-analytics\.com|\bgtag\(|"
                r"analytics\.tiktok\.com|\bttq\.|clarity\.ms|static\.hotjar\.com|snap\.licdn\.com|@next/third-parties", I), False),
    ("server-events", "MKT-4/VEN-3", "Customer data may be sent to an ad platform", CODE,
     re.compile(r"graph\.facebook\.com[^\"'`]*/events|customaudiences|custom_audience", I), False),
    ("ai-vendor", "VEN-3/NOT-1", "AI provider: check data sent, contract, transfer, notice", CODE,
     re.compile(r"(?:from|require\(|import)\s*[\"'(]*(?:openai|@?anthropic|@google/gen(?:erative-ai|ai)|@ai-sdk/|cohere|mistralai)|"
                r"api\.(?:openai|anthropic)\.com", I), False),
    ("vendor", "VEN-1", "External service that may receive personal data", CODE,
     re.compile(r"(?:from|require\(|import)\s*[\"'(]*(?:@sentry/|posthog|mixpanel|@segment/|twilio|@sendgrid/|resend|"
                r"nodemailer|firebase|@supabase/|@neondatabase/|@aws-sdk/|cloudinary|stripe)", I), False),
    ("pii-log", "SEC-6", "Personal data may be written to logs", CODE,
     re.compile(r"(?:console\.(?:log|info|warn|error|debug)|logger\.\w+|log\.\w+|Log::\w+|\bprint|error_log|dd)\s*\([^\n]*"
                r"(?:\b(?:req(?:uest)?\.body|password|passport|nic|phone|email|customer|formData)\b|\$request->all\(\))", I), True),
    ("pii-url", "SEC-6", "Personal data may be placed in a URL", CODE,
     re.compile(r"[?&](?:email|phone|mobile|nic|passport|name|dob)=\s*(?:\$\{|[\"']\s*[+.])", I), True),
    ("public-env", "SEC-5", "Secret-like value exposed to the browser", CODE | {".env"},
     re.compile(r"\b(?:NEXT_PUBLIC|VITE|REACT_APP|NUXT_PUBLIC)_\w*(?:SECRET|PRIVATE|PASSWORD|SERVICE_ROLE|ACCESS_TOKEN)\w*", I), True),
    ("secret", "SEC-5", "Possible hard-coded secret: rotate if real", CODE | DATA | {".env"},
     re.compile(r"(?:sk_live_\w{16,}|sk-(?:ant-|proj-)?[\w-]{24,}|AKIA[0-9A-Z]{16}|EAA[A-Za-z0-9]{40,}|AIza[\w-]{35}|"
                r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY|(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?)://[^:\s\"'$]+:[^@\s\"'$]{4,}@)"), True),
    ("weak-hash", "SEC-8", "Weak password hashing", CODE,
     re.compile(r"(?:md5|sha1)\s*\([^)\n]*pass|createHash\([\"'](?:md5|sha1|sha256)[\"']\)[^\n]*pass", I), False),
    ("public-acl", "SEC-7", "Storage may be public", CODE | DATA | SCHEMA,
     re.compile(r"public-read|allow read(?:, write)?: if true|[\"']?public[\"']?\s*:\s*true[^\n]*bucket|createBucket\([^\n]*public\s*:\s*true", I), False),
    ("browser-store", "SEC-4", "Personal data or token in browser storage", CODE,
     re.compile(r"(?:localStorage|sessionStorage)\.setItem\([^\n]*(?:token|email|phone|nic|passport|user|customer)", I), False),
    ("http", "SEC-1", "Form or request over plain HTTP", CODE | MARKUP,
     re.compile(r"(?:action=|fetch\(|axios\.\w+\()\s*[\"'`]http://(?!localhost|127\.0\.0\.1)", I), False),
    ("real-nic", "MIN-5", "Value shaped like a Sri Lankan NIC in the repository", CODE | DATA | {".sql"},
     re.compile(r"(?<![\w.])(?:\d{2}(?:[0-3]\d\d|[5-8]\d\d)\d{4}[VvXx]|(?:19|20)\d{2}(?:[0-3]\d\d|[5-8]\d\d)\d{5})(?![\w.])"), True),
]
PRESENCE = [
    ("privacy-page", "NOT-1/NOT-2", "privacy notice page or link", re.compile(r"privacy[-_ ]?(?:policy|notice)|[\"'/]privacy\b", I)),
    ("consent-tool", "NOT-6", "consent handling for trackers", re.compile(r"cookie[-_ ]?consent|consent[-_ ]?(?:banner|mode|manager|provider|event)|useConsent|cookiebot|onetrust|klaro", I)),
    ("retention", "MIN-4", "automatic deletion or retention job", re.compile(r"retention|delete_?after|purge_?(?:old|expired)|prunable|expires?_?at", I)),
    ("rights", "RIG-2", "tooling to export or erase one person's data", re.compile(r"(?:export|erase|delete|anonymi[sz]e)_?(?:my_?)?(?:subject|user|customer|account|personal)_?(?:data)?", I)),
    ("unsubscribe", "MKT-3", "marketing opt-out", re.compile(r"unsubscribe|opt[-_]?out|suppression", I)),
]


def kind(path):
    return ".env" if path.name.startswith(".env") else path.suffix.lower()


def walk(root):
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            p = Path(base) / name
            if name in SKIP_FILES or ".min." in name or p.is_symlink():
                continue
            if kind(p) in CODE | MARKUP | SCHEMA | DATA | {".env"}:
                yield p


def scan(root):
    hits = {r[0]: [] for r in RULES}
    present = {p[0]: [] for p in PRESENCE}
    count, skipped = 0, []
    for p in walk(root):
        rel = p.relative_to(root).as_posix() if root.is_dir() else p.name
        try:
            if p.stat().st_size > MAX_BYTES:
                skipped.append(rel)
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            skipped.append(rel)
            continue
        count += 1
        ext = kind(p)
        for pid, _, _, rx in PRESENCE:
            if ext in CODE | MARKUP | SCHEMA and (rx.search(rel) or rx.search(text)):
                present[pid].append(rel)
        for n, line in enumerate(text.splitlines(), 1):
            if len(line) > 4000:
                line = line[:4000]
            matched = [r[0] for r in RULES if ext in r[3] and r[4].search(line)]
            if matched:
                # Hide the line under every rule if any sensitive pattern matches, whatever the file type.
                shown = "[hidden]" if any(r[5] and r[4].search(line) for r in RULES) else clean(line)
                for rid in matched:
                    hits[rid].append({"file": rel, "line": n, "text": shown})
    return hits, present, count, skipped


def clean(line):
    s = " ".join(line.split())
    s = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[email]", s)
    s = re.sub(r"\+?\d[\d\s-]{7,}\d", "[number]", s)
    s = s.replace("`", "'").replace("|", "/")
    return s[:117] + "..." if len(s) > 120 else s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--max-per-rule", type=int, default=15)
    a = ap.parse_args()
    root = Path(a.path).resolve()
    if not root.is_dir():
        sys.exit(f"Not a folder: {root}")
    hits, present, count, skipped = scan(root)
    if not count:
        sys.exit("No supported files found. Nothing was checked.")
    if a.format == "json":
        print(json.dumps({"files_scanned": count, "skipped": skipped, "leads": [
            {"rule": r[0], "control": r[1], "title": r[2], "count": len(hits[r[0]]), "items": hits[r[0]]}
            for r in RULES if hits[r[0]]], "presence": {p[0]: {"control": p[1], "found_in": present[p[0]]} for p in PRESENCE}}, indent=2))
        return
    print(f"# PDPA code scan\n\nFiles scanned: {count}. These are leads to confirm, not verdicts.\n")
    for rid, control, title, *_ in RULES:
        found = hits[rid]
        if not found:
            continue
        print(f"## {title} ({control}): {len(found)}\n")
        for h in found[:a.max_per_rule]:
            print(f"- {h['file']}:{h['line']} `{h['text']}`")
        if len(found) > a.max_per_rule:
            print(f"- ...and {len(found) - a.max_per_rule} more (raise --max-per-rule)")
        print()
    print("## Signs of expected features\n")
    for pid, control, title, _ in PRESENCE:
        f = present[pid]
        print(f"- {title} ({control}): " + (f"found in {len(f)} file(s), e.g. {f[0]}" if f else "**no sign found**"))
    if skipped:
        print(f"\nSkipped (too large or unreadable): {', '.join(skipped[:20])}")
    print("\nNot covered: vendor settings, contracts, production config, git history, staff practice, chat apps and spreadsheets.")


if __name__ == "__main__":
    main()
