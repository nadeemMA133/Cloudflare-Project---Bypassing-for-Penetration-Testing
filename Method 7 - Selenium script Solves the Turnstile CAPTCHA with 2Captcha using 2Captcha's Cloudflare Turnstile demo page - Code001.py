# solve the captcha
result = solver.turnstile(sitekey=sitekey, url=url)
captcha_token = result["code"]

# wait for the page to be ready for interaction
time.sleep(2)

# insert the token into the textarea
textarea = driver.execute_script(
    "return document.querySelector('input[name=\"cf-turnstile-response\"]');"
)
driver.execute_script("arguments[0].value = arguments[1];", textarea, captcha_token)

# wait for the token to be set
time.sleep(2)

# get the check button element
check_button = driver.find_element(By.CSS_SELECTOR, 'button[data-action="demo_action"]')

# scroll to the button to ensure the check button is in view
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", check_button)
time.sleep(0.5)

# click the "Check" button
check_button.click()

# wait for either success or failure message
wait = WebDriverWait(driver, 10)
try:
    success = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "p._successMessage_1ndnh_1"))
    )
    print(success.text)
except Exception:
    try:
        error = WebDriverWait(driver, 3).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div._alertBody_bl73y_16"))
        )
        print(error.text)
    except Exception:
        print("Neither success nor error message appeared.")

driver.quit()# pip3 install twocaptcha selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from twocaptcha import TwoCaptcha

# set up 2Captcha solver
solver = TwoCaptcha("<2Captcha_API_KEY>")

# set up the WebDriver in headless mode
options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)

# open the target site
url = "https://2captcha.com/demo/cloudflare-turnstile"
driver.get(url)

# wait for the page to load
time.sleep(5)

# extract the sitekey
sitekey_elem = driver.find_element(By.CSS_SELECTOR, ".cf-turnstile")
sitekey = sitekey_elem.get_attribute("data-sitekey")