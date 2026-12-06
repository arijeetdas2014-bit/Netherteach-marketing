"""Checks that sign-up links on the built pricing page follow the monthly/yearly switch.
Run after `node build.mjs` with a local server on port 8765: python3 tools/check_signup_links.py
"""
import base64
import json

from playwright.sync_api import sync_playwright


def plan_of(href):
    token = href.split('c=')[1].split('.')[0]
    token += '=' * (-len(token) % 4)
    return json.loads(base64.urlsafe_b64decode(token))


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto('http://localhost:8765/pricing.html')
    page.wait_for_timeout(500)

    def cards():
        return [plan_of(h) for h in page.eval_on_selector_all('a[data-signup-plan]', 'els => els.map(e => e.href)')]

    def cta():
        return plan_of(page.eval_on_selector('[data-cta]', 'e => e.href'))

    print('default ', cards(), cta())
    page.locator('[data-bill-pick=monthly]').first.click()
    page.wait_for_timeout(200)
    print('monthly ', cards(), cta())
    page.locator('button[data-plan=starter]').first.click()
    page.wait_for_timeout(200)
    print('starter ', cta())
    print('errors  ', errors)
    browser.close()
