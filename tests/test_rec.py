import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    expect(page.get_by_role("img", name="company-branding")).to_be_visible()
    expect(page.get_by_role("heading")).to_contain_text("Login")
    expect(page.locator("#app")).to_match_aria_snapshot("- img \"company-branding\"\n- heading \"Login\" [level=5]\n- paragraph: \"Username : Admin\"\n- paragraph: \"Password : admin123\"\n- text:  Username\n- textbox \"Username\"\n- text:  Password\n- textbox \"Password\"\n- button \"Login\"\n- paragraph: Forgot your password?\n- link:\n  - /url: https://www.linkedin.com/company/orangehrm/mycompany/\n- link:\n  - /url: https://www.facebook.com/OrangeHRM/\n- link:\n  - /url: https://twitter.com/orangehrm?lang=en\n- link:\n  - /url: https://www.youtube.com/c/OrangeHRMInc\n- paragraph: OrangeHRM OS 5.8\n- paragraph:\n  - text: /© \\d+ - \\d+/\n  - link \"OrangeHRM, Inc\":\n    - /url: http://www.orangehrm.com\n  - text: . All rights reserved.")

    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").press("CapsLock")
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").press("CapsLock")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("menuitem", name="Logout").click()
    