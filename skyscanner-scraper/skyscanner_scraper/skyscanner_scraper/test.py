from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.skyscanner.co.in")

    time.sleep(30)  # browser khula rahe

    print("Page title:", page.title())
