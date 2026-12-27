"""Selenium with Chrome: a proxy login, and a new connection for each browser context.

    pip install "selenium>=4.55"
"""
import os

from selenium import webdriver

host = os.environ.get("PROXY_HOST", "127.0.0.1:8899")
user = os.environ.get("PROXY_USER", "user")
password = os.environ.get("PROXY_PASS", "pass")
target = os.environ.get("TARGET", "https://example.com/")

options = webdriver.ChromeOptions()
options.enable_bidi = True  # needed for the login
options.add_argument("--headless=new")
options.add_argument(f"--proxy-server=http://{host}")  # no username here, Chrome refuses it
driver = webdriver.Chrome(options=options)

try:
    for number in (1, 2):
        # With many providers the username holds the session or the country.
        # Put a different one here for each context: Chrome signs in again.
        login = driver.network.add_auth_handler(user, password)
        context = driver.browser.create_user_context()
        tab = driver.browsing_context.create(type="tab", user_context=context)
        driver.browsing_context.navigate(context=tab, url=target, wait="complete")
        driver.switch_to.window(tab)
        print(number, driver.title)
        driver.browser.remove_user_context(context)
        driver.network.remove_auth_handler(login)
finally:
    driver.quit()
