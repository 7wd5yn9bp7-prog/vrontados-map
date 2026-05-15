import sys
import os
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        html_content = ""
        with open('index.html', 'r', encoding='utf-8') as f:
            html_content = f.read()

        page.set_content(html_content)

        page.evaluate("""
            window.google = {
                maps: {
                    Map: function() {
                        return {
                            panTo: () => {},
                            setZoom: () => {},
                            getMapTypeId: () => 'roadmap',
                            setMapTypeId: () => {},
                            getStreetView: () => ({ setPosition: () => {}, setVisible: () => {} }),
                            fitBounds: () => {}
                        };
                    },
                    Marker: function() {
                        return {
                            addListener: () => {},
                            getPosition: () => ({}),
                            setAnimation: () => {}
                        };
                    },
                    InfoWindow: function() {
                        return {
                            open: () => {},
                            close: () => {}
                        };
                    },
                    Animation: { DROP: 1, BOUNCE: 2 },
                    ControlPosition: { RIGHT_CENTER: 1 },
                    LatLngBounds: function() {
                        return {
                            extend: () => {}
                        };
                    }
                }
            };
        """)

        page.evaluate("initMap()")

        # Test setActiveCard
        page.evaluate("setActiveCard(0)")
        active_cards = page.evaluate("document.querySelectorAll('.place-card.active').length")
        assert active_cards == 1, f"Expected 1 active card, got {active_cards}"

        page.evaluate("setActiveCard(1)")
        active_cards = page.evaluate("document.querySelectorAll('.place-card.active').length")
        assert active_cards == 1, f"Expected 1 active card, got {active_cards}"

        # Test fitAllMarkers
        page.evaluate("fitAllMarkers()")
        active_cards = page.evaluate("document.querySelectorAll('.place-card.active').length")
        assert active_cards == 0, f"Expected 0 active cards, got {active_cards}"

        print("Test passed successfully.")
        browser.close()

if __name__ == '__main__':
    run()
