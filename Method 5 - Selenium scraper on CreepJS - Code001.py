# import the required libraries
from selenium import webdriver
import time

# set up the WebDriver for Chrome
options = webdriver.ChromeOptions()

# initialize the Chrome WebDriver
driver = webdriver.Chrome(options=options)

# open the specified URL
driver.get('https://abrahamjuliot.github.io/creepjs/')

# wait for 60 seconds
time.sleep(60)

# close the browser
driver.quit()