import os
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        filepath = os.path.abspath('index.html')
        page.goto(f"file://{filepath}")

        page.evaluate("""
            const style = document.createElement('style');
            style.innerHTML = `
                button:focus-visible {
                    outline: 2px solid #1a73e8;
                    outline-offset: 2px;
                }
            `;
            document.head.appendChild(style);
        """)

        page.evaluate("document.getElementById('loadingOverlay').style.display = 'none';")

        page.keyboard.press('Tab')

        page.screenshot(path="focus_after.png")

        browser.close()

if __name__ == "__main__":
    run()
