"""Scanner tests. Run: python3 -m unittest discover tests"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCANNER = Path(__file__).parent.parent / "skills/sri-lanka-pdpa-compliance/scripts/pdpa_scan.py"
# Made-up values, joined here so secret scanners do not flag this file.
SECRET = "sk_" + "live_" + "a1B2" * 6
NIC = "90123" + "4567V"


def run(files, *args):
    with tempfile.TemporaryDirectory() as d:
        for name, text in files.items():
            p = Path(d) / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        return subprocess.run([sys.executable, "-I", str(SCANNER), d, *args], capture_output=True, text=True)


def leads(files):
    out = run(files, "--format", "json")
    assert out.returncode == 0, out.stderr
    return {x["rule"]: x["items"] for x in json.loads(out.stdout)["leads"]}


class Detection(unittest.TestCase):
    def test_finds_expected_leads(self):
        cases = {
            "pii-field": ("schema.prisma", "  phone String"),
            "special-field": ("schema.prisma", "  religion String"),
            "pii-form": ("form.html", '<input name="passport">'),
            "file-upload": ("form.html", '<input type="file">'),
            "prechecked": ("form.html", '<input type="checkbox" checked>'),
            "bundled-consent": ("terms.md", "By using this site you agree to our terms."),
            "tracker": ("app.js", "fbq('init', '1')"),
            "ai-vendor": ("app.ts", "import OpenAI from 'openai'"),
            "pii-log": ("app.js", "console.log(req.body)"),
            "pii-url": ("app.js", "go(`/find?email=${email}`)"),
            "public-env": ("app.js", "process.env.NEXT_PUBLIC_API_SECRET"),
            "secret": (".env.local", f"KEY={SECRET}"),
            "weak-hash": ("login.php", "md5($password)"),
            "browser-store": ("app.js", "localStorage.setItem('token', t)"),
            "http": ("app.js", "fetch('http://example.com')"),
            "real-nic": ("seed.sql", f"INSERT INTO t VALUES ('{NIC}');"),
        }
        for rule, (name, text) in cases.items():
            with self.subTest(rule):
                self.assertEqual(leads({name: "\n" + text}).get(rule, [{}])[0].get("line"), 2)

    def test_ignores_safe_code(self):
        found = leads({
            "form.html": '<input type="checkbox">',
            "app.js": "fetch('http://localhost:3000')\nconsole.log('ready')",
            "node_modules/x/index.js": "fbq('init', '1')",
        })
        self.assertEqual(found, {})


class Masking(unittest.TestCase):
    def test_sensitive_values_never_printed(self):
        # Each line also matches a rule that normally shows the line.
        files = {
            "a.js": f"gtag('config', '{SECRET}')",
            "b.html": f'<script>gtag("set", "{SECRET}")</script>',
            "c.js": f"localStorage.setItem('user', '{NIC}')",
            "d.js": "localStorage.setItem('user', 'nimal@example.com 077 123 4567')",
        }
        for fmt in ("md", "json"):
            out = run(files, "--format", fmt).stdout
            self.assertIn("d.js", out)
            for value in (SECRET, NIC, NIC[:-1], "nimal@example.com", "077 123 4567"):
                with self.subTest(fmt=fmt, value=value[:7]):
                    self.assertNotIn(value, out)


class Cli(unittest.TestCase):
    def test_empty_folder_is_an_error_not_a_pass(self):
        out = run({})
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("Nothing was checked", out.stderr)

    def test_presence(self):
        out = run({"footer.html": '<a href="/privacy">Privacy</a>'}, "--format", "json")
        presence = json.loads(out.stdout)["presence"]
        self.assertEqual(presence["privacy-page"]["found_in"], ["footer.html"])
        self.assertEqual(presence["unsubscribe"]["found_in"], [])


if __name__ == "__main__":
    unittest.main()
