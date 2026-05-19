import os
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # We need to test the focus visible
        filepath = os.path.abspath('index.html')
        page.goto(f"file://{filepath}")

        # Press Tab to focus the first interactive element
        page.keyboard.press('Tab')

        # Check focus
        focused_element = page.evaluate("document.activeElement.tagName")
        focused_classes = page.evaluate("document.activeElement.className")
        print(f"Focused element: {focused_element}, Classes: {focused_classes}")

        browser.close()

if __name__ == "__main__":
    run()
