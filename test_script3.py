import os
import re
from playwright.sync_api import sync_playwright

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        with open('index_test.html', 'r', encoding='utf-8') as f:
            html = f.read()

        html = re.sub(r'<script async defer.*?src="https://maps.googleapis.com.*?</script>', '', html, flags=re.DOTALL)

        page.set_content(html)

        page.evaluate('''() => {
            window.google = {
                maps: {
                    Map: class {
                        panTo() {}
                        setZoom() {}
                        getMapTypeId() { return 'roadmap'; }
                        setMapTypeId() {}
                        getStreetView() { return { setPosition: () => {}, setVisible: () => {} }; }
                        fitBounds() {}
                    },
                    Marker: class {
                        constructor() {}
                        addListener(event, cb) {
                            this.cb = cb;
                        }
                        getPosition() { return {}; }
                        setAnimation() {}
                        click() { if(this.cb) this.cb(); }
                    },
                    InfoWindow: class {
                        constructor(opts) { this.content = opts.content; }
                        open() {}
                        close() {}
                    },
                    LatLngBounds: class {
                        extend() {}
                    },
                    Animation: { DROP: 1, BOUNCE: 2 },
                    ControlPosition: { RIGHT_CENTER: 1 }
                }
            };
        }''')

        page.evaluate('initMap()')
        page.evaluate('renderGalleryCards()')

        places_count = page.evaluate('document.querySelectorAll("#placesList > div").length')
        assert places_count == 7, f"Expected 7 place cards, found {places_count}"

        gallery_count = page.evaluate('document.querySelectorAll("#galleryGrid > div").length')
        assert gallery_count == 7, f"Expected 7 gallery cards, found {gallery_count}"

        first_place_title = page.evaluate('document.querySelector("#placesList > div > h3").textContent')
        assert "Μονή Μυρσινιδίου" in first_place_title, f"Incorrect title: {first_place_title}"

        print("Playwright test on index_test.html passed!")
        browser.close()

if __name__ == '__main__':
    run_test()
