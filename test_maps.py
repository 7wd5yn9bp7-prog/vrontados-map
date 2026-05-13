from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(f"file://{os.path.abspath('index.html')}")
        try:
            page.wait_for_selector('#loadingOverlay.hidden', timeout=10000)
            print("Map loaded successfully")
        except Exception as e:
            print("Map loading failed:", str(e))

        browser.close()

if __name__ == '__main__':
    run()
