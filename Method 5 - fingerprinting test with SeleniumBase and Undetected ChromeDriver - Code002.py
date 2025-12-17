# pip3 install seleniumbase
from seleniumbase import Driver
from time import sleep

# initialize driver with in GUI mode with UC enabled
driver = Driver(uc=True, headless=False)

# set the target URL
url = "https://abrahamjuliot.github.io/creepjs/"

# open URL using UC mode with a 4-second reconnect time
driver.uc_open_with_reconnect(url, reconnect_time=4)

sleep(60)

# close the browser and end the session
driver.quit()