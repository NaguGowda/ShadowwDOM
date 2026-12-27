from playwright.sync_api import Page


def test_shadoDOMs(page:Page):
    page.goto("git init/")

    # Playwright pierces the shadow DOM automatically
    search_input = page.locator("#input")
    search_input.fill("Python Programming")
    search_input.press("Enter")

    page.wait_for_timeout(3000)  # Wait to observe results
    page.close()

