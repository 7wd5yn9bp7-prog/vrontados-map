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
                    outline: none;
                    box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.4);
                }
            `;
            document.head.appendChild(style);
        """)

        page.evaluate("document.getElementById('loadingOverlay').style.display = 'none';")

        # Focus on map-btn
        page.evaluate("document.getElementById('viewToggle').focus()")

        page.screenshot(path="focus_map_btn.png")

        # Focus on sidebar toggle
        page.evaluate("document.getElementById('sidebarToggle').focus()")
        page.screenshot(path="focus_sidebar_toggle.png")

        browser.close()

if __name__ == "__main__":
    run()
