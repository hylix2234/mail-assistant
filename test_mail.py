import unittest
from collections import Counter
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / "skills" / "mail-assistant" / "scripts"))
from demo import inbox
from report import normalize, render
from check_draft import check


class ReportTests(unittest.TestCase):
    def test_waiting(self):
        data = inbox()
        first = data["waiting"][0]
        data["waiting"] += [first, first | {"id": "changed", "last": "other"},
                            first | {"id": "recent", "at": data["end"]},
                            first | {"id": "unsafe", "suspicious": True},
                            first | {"id": data["threads"][0]["id"]}]
        result = normalize(data)
        self.assertEqual([r["days"] for r in result["waiting"]], [9, 5, 3])
        self.assertEqual(result["total"], 51)
        self.assertEqual(normalize(result), result)

    def test_counts_and_guards(self):
        data = inbox()
        data["threads"].append(data["threads"][0])
        rows = normalize(data)["threads"]
        self.assertEqual(Counter(r["kind"] for r in rows), dict(reply=6, read=5, low=38, suspicious=2))
        data["threads"][1]["answered"] = True
        data["threads"][2]["suspicious"] = True
        data["threads"].reverse()
        safe = normalize(data)["threads"]
        self.assertEqual(safe[0]["sender"], "Dana Whitfield")
        self.assertEqual(sum("draft" in r for r in safe), 4)
        self.assertFalse(any(r.get("draft") for r in safe if r["kind"] != "reply"))
        with self.assertRaises(ValueError):
            normalize({"error": "no access"})

    def test_preflight(self):
        data = inbox()
        r = data["threads"][0]
        live = dict(account=data["account"], id=r["id"], last=r["last"], address=r["address"],
                    number=1, complete=True, drafts=[])
        self.assertTrue(check(data, live).startswith("blocked"))
        data["demo"] = False
        self.assertTrue(check(data, live).startswith("ready"))
        for change in [dict(drafts=["existing"]), dict(last="new"), dict(account="different"),
                       dict(complete=False), dict(number=45), dict(address="another")]:
            self.assertTrue(check(data, live | change).startswith("blocked"))

    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            page = browser.new_page(viewport={"width":1280,"height":900}, timezone_id="UTC", locale="en-US")
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.set_content(render(inbox()))
            page.set_default_timeout(3000)
            self.assertEqual(page.locator(".item").count(), 51)
            page.screenshot(path="test-results/desktop.png", full_page=True)
            page.click('[data-kind="waiting"]')
            self.assertEqual(page.locator(".item").count(), 3)
            self.assertIn("Sent 9 days ago", page.inner_text("article"))
            self.assertEqual(page.locator("article .primary").count(), 0)
            page.click('[data-kind="all"]')
            page.click("article .primary")
            page.keyboard.press("j")
            self.assertIn("Priya", page.inner_text("article"))
            page.click("article .primary")
            page.click("#review")
            self.assertIn("#1, #2", page.input_value("textarea"))
            self.assertNotIn("Save", page.input_value("textarea"))
            page.click("#clear")
            page.select_option("select", "sender")
            self.assertIn("Account Support", page.locator(".item").first.inner_text())
            page.select_option("select", "rank")
            page.click("#next")
            self.assertIn("receipts",page.inner_text("#task"))
            page.click("#prev")
            for kind, size in [("low",38),("read",5),("suspicious",2),("reply",6)]:
                page.click(f'[data-kind="{kind}"]')
                self.assertEqual(page.locator(".item").count(), size)
            page.fill("input","jamie")
            page.click(".item")
            self.assertIn("Hi Jamie",page.inner_text(".draft"))
            page.set_viewport_size({"width":375,"height":820})
            page.screenshot(path="test-results/mobile.png", full_page=True)
            self.assertTrue(page.evaluate("document.body.scrollWidth<=innerWidth"))
            data = inbox()
            data["demo"] = False
            data["threads"][0]["subject"] = "</script><img src=x>"
            page.goto("about:blank")
            page.set_content(render(data))
            self.assertEqual(page.locator("img").count(),0)
            self.assertEqual(page.locator("a").count(),1)
            page.click("article .primary")
            page.click("#review")
            self.assertIn("Save only these reviewed Gmail drafts from this report: #1.", page.input_value("textarea"))
            page.click("#close")
            page.click('[data-kind="suspicious"]')
            self.assertEqual(page.locator(".draft").count(), 0)
            data["threads"] = []
            page.goto("about:blank")
            page.set_content(render(data))
            self.assertIn("No incoming",page.inner_text("article"))
            data["partial"]="Pagination failed"
            page.goto("about:blank")
            page.set_content(render(data))
            self.assertIn("Pagination failed",page.inner_text("#notice"))
            self.assertEqual(errors,[])
            browser.close()
