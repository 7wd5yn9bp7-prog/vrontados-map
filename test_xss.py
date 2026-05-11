from playwright.sync_api import sync_playwright
import os
import re

def test_security():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Read HTML content
        with open('index.html', 'r', encoding='utf-8') as f:
            html_content = f.read()

        # Add a malicious place to test XSS
        malicious_place = """
            {
                id: 99,
                name: "<img src='x' onerror='window.xss_triggered=true'>",
                description: "<script>window.xss_triggered=true</script>",
                lat: 38.4,
                lng: 26.1
            }
        """
        html_content = html_content.replace('const places = [', f'const places = [{malicious_place},')

        # We need to mock Google Maps API before loading the page
        # Since it uses dynamic script loading, we'll strip the script tag and inject mock
        html_content = re.sub(r'<script async defer.*?src="https://maps.googleapis.com.*?</script>', '', html_content, flags=re.DOTALL)

        page.set_content(html_content)

        # Inject Google Maps Mock
        page.evaluate('''
            window.google = {
                maps: {
                    Map: function() {
                        return {
                            setZoom: () => {},
                            panTo: () => {},
                            getMapTypeId: () => 'roadmap',
                            setMapTypeId: () => {},
                            getStreetView: () => ({ setPosition: () => {}, setVisible: () => {} }),
                            fitBounds: () => {}
                        };
                    },
                    Marker: function() {
                        return {
                            addListener: () => {},
                            getPosition: () => {},
                            setAnimation: () => {}
                        };
                    },
                    InfoWindow: function() {
                        return {
                            open: () => {},
                            close: () => {}
                        };
                    },
                    LatLngBounds: function() {
                        return {
                            extend: () => {}
                        };
                    },
                    Animation: {
                        DROP: 1,
                        BOUNCE: 2
                    },
                    ControlPosition: {
                        RIGHT_CENTER: 1
                    }
                }
            };
        ''')

        # Initialize map to trigger rendering
        page.evaluate('initMap()')

        # Check if XSS was triggered
        xss_triggered = page.evaluate('window.xss_triggered')
        print(f"XSS Triggered: {xss_triggered}")

        browser.close()

if __name__ == '__main__':
    test_security()
