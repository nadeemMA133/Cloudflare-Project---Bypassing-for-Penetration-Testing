# pip3 install seleniumbase
from seleniumbase import Driver

# initialize driver with UC mode enabled
driver = Driver(uc=True)

# set target URL
url = "https://www.scrapingcourse.com/cloudflare-challenge"

# open URL using UC mode with a 4-second
driver.uc_open_with_reconnect(url, reconnect_time=4)

driver.sleep(10)

# attempt to click the CAPTCHA checkbox
driver.uc_gui_click_captcha()

# wait for CAPTCHA solving
driver.sleep(10)

# ... scraping logic

# close the browser and end the session
driver.quit()