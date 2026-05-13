from playwright.sync_api import sync_playwright
import os
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(f"file://{os.path.abspath('index.html')}")
        page.wait_for_selector('#loadingOverlay.hidden', timeout=10000)

        # Test querySelectorAll performance difference
        page.evaluate("""
            window.perfTest = function() {
                // Generate a lot of DOM elements to make performance noticeable
                for (let i = 0; i < 10000; i++) {
                    const div = document.createElement('div');
                    div.className = 'place-card';
                    if (i === 5000) div.classList.add('active');
                    document.body.appendChild(div);
                }

                const start1 = performance.now();
                document.querySelectorAll('.place-card').forEach(card => card.classList.remove('active'));
                const end1 = performance.now();

                // Add active back
                document.querySelectorAll('.place-card')[5000].classList.add('active');

                const start2 = performance.now();
                document.querySelectorAll('.place-card.active').forEach(card => card.classList.remove('active'));
                const end2 = performance.now();

                return {
                    all: end1 - start1,
                    activeOnly: end2 - start2
                };
            }
        """)

        result = page.evaluate('window.perfTest()')
        print(f"querySelectorAll('.place-card'): {result['all']} ms")
        print(f"querySelectorAll('.place-card.active'): {result['activeOnly']} ms")

        browser.close()

if __name__ == '__main__':
    run()
