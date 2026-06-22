from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    def handle_response(response):

        url = response.url

        if "api" in url.lower() or "feed" in url.lower():

            print(url)

    page.on("response", handle_response)

    page.goto(
        "https://www.msn.com/en-in",
        wait_until="domcontentloaded",
        timeout=60000
    )

    page.wait_for_timeout(10000)

    browser.close()