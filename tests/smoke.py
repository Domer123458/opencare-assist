"""Browser smoke test using only synthetic care data."""
from pathlib import Path
import shutil
import threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    with sync_playwright() as p:
        executable = shutil.which("chromium")
        browser = p.chromium.launch(**({"executable_path": executable} if executable else {}))
        page = browser.new_page(viewport={"width": 1280, "height": 900}, accept_downloads=True)
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.goto(f"http://127.0.0.1:{server.server_port}")
        assert page.locator("#cards button").count() == 12
        page.get_by_role("button", name="I want water").click()
        assert page.locator("#phrase").inner_text() == "I want water"
        page.locator("#lang").select_option("cs")
        assert page.locator("#phrase").inner_text() == "Chci vodu"
        page.locator("#lang").select_option("sk")
        assert page.locator("#phrase").inner_text() == "Chcem vodu"
        page.locator("#lang").select_option("en")
        page.locator("#t-board").focus()
        page.keyboard.press("ArrowRight")
        assert page.locator("#routine").is_visible()
        page.locator("#activity").fill("Read a book")
        page.locator("#time").fill("15:30")
        page.get_by_role("button", name="Add activity").click()
        page.get_by_label("Read a book").check()
        assert "1 / 6" in page.locator("#progressLabel").inner_text()
        page.locator("#t-notes").click()
        page.get_by_role("button", name="Good", exact=True).click()
        page.locator("#note").fill("Synthetic observation")
        page.get_by_role("button", name="Save note").click()
        assert "Synthetic observation" in page.locator("#noteList").inner_text()
        assert page.evaluate("localStorage.getItem('opencare-assist-v1')") is None
        page.locator("#t-settings").click()
        page.locator("#persist").check()
        page.reload()
        page.locator("#t-notes").click()
        assert "Synthetic observation" in page.locator("#noteList").inner_text()
        page.locator("#t-settings").click()
        with page.expect_download() as info:
            page.locator("#export").click()
        assert info.value.suggested_filename == "opencare-assist-data.json"
        page.locator("#persist").uncheck()
        assert page.evaluate("localStorage.getItem('opencare-assist-v1')") is None
        page.once("dialog", lambda dialog: dialog.accept())
        page.locator("#clear").click()
        page.locator("#t-notes").click()
        assert "No notes yet." in page.locator("#noteList").inner_text()
        page.locator("#t-routine").click()
        assert page.locator("#routineList input").count() == 5
        page.set_viewport_size({"width": 390, "height": 844})
        for tab in ["board", "routine", "notes", "settings"]:
            page.locator("#t-" + tab).click()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), tab
        page.locator("#t-board").click()
        assert not errors, errors
        print("PASS: communication, 3 languages, keyboard, routine, notes, privacy, download, reset and mobile layout")
        browser.close()
finally:
    server.shutdown()
