import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

options = Options()
options.use_chromium = True
driver = webdriver.Edge(options=options)
driver.get("https://ozh.github.io/cookieclicker/")

click_cookie = True

language_select = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#langSelect-EN")))
language_select.click()

cookie = driver.find_element(By.ID, value= "bigCookie")

while click_cookie:
    try:
        cookie = driver.find_element(By.ID, "bigCookie")
        cookie.click()
        cookie_score = driver.find_element(By.ID, "cookies")
        current_score = cookie_score.text.split()[0]

    except StaleElementReferenceException:
        continue
    time.sleep(0.2)


input("Press Enter to close the browser...")
driver.quit()

