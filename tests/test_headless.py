from pathlib import Path
from sys import exit, platform
from unittest import TestCase, mock

from src.chromium import Chromium
from src.screenshot import Screenshot

# Testing the virtual display only in the Ubuntu Docker container
if platform == "darwin":
    HEADLESS = True
    VIRTUAL_DISPLAY = False
elif platform == "linux":
    from pyvirtualdisplay import Display

    HEADLESS = False
    VIRTUAL_DISPLAY = True
    print("I'm on LINUX!")
else:
    exit("GTFO!")

TEST_PATH = Path(__file__).parent


class TestHeadless(TestCase):
    @mock.patch("src.notify.Notifier")
    def setUp(self, notifier_mock) -> None:
        if VIRTUAL_DISPLAY:
            self.d = Display()
            self.d.start()

        self.chromium = Chromium(headless=HEADLESS)
        self.chromium.context.new_page()
        self.page = self.chromium.context.pages[0]

        self.screenshot = Screenshot(notifier=notifier_mock, path=TEST_PATH)

    def tearDown(self) -> None:
        self.chromium.clean()
        if VIRTUAL_DISPLAY:
            self.d.stop()

    def test_user_agent_is_valid(self):
        self.page.goto("https://bot.sannysoft.com/")
        self.screenshot.take_screenshot(
            self.page, f"fingerprint_report_{platform}", full_page=True
        )

        user_agent = self.page.locator("tr:has-text('PHANTOM_UA')").inner_text().lower()

        self.assertIn(
            "chrome",
            user_agent,
            "Not using Chrome, which should be weird at this point...",
        )

        self.assertNotIn(
            "headless",
            user_agent,
            f"User agent exposes headless Chromium! - platform {platform}",
        )

    def test_desktop_chrome_identity_matches_browser_version(self):
        user_agent, client_hints = Chromium._desktop_chrome_identity("159.0.7339.80")

        self.assertIn("Chrome/159.0.0.0", user_agent)
        self.assertNotIn("HeadlessChrome", user_agent)
        self.assertIn('"Chromium";v="159"', client_hints["sec-ch-ua"])
        self.assertIn('"Google Chrome";v="159"', client_hints["sec-ch-ua"])
        self.assertEqual(client_hints["sec-ch-ua-mobile"], "?0")
        self.assertEqual(client_hints["sec-ch-ua-platform"], '"Linux"')

    def test_context_sends_desktop_client_hints(self):
        seen_headers = {}

        def handle(route):
            seen_headers.update(route.request.headers)
            route.fulfill(status=200, body="ok")

        self.page.route("https://example.com/", handle)
        self.page.goto("https://example.com/")

        self.assertNotIn("headless", seen_headers["user-agent"].lower())
        self.assertIn('"Google Chrome";v="', seen_headers["sec-ch-ua"])
        self.assertEqual(seen_headers["sec-ch-ua-mobile"], "?0")
        self.assertEqual(seen_headers["sec-ch-ua-platform"], '"Linux"')
