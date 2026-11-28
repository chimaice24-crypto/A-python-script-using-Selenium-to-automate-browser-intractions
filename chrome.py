from selenium import webdriver
from selenium.webdriver.common.by import By
import time,sys
try:
    print("yh")
    browser=webdriver.Chrome()
    browser.get("http://inventwithpython.com")
    browser.maximize_window()
    time.sleep(2)
    print(browser.current_url)
    print(browser.title)
except Exception as e:
    print(f"error: {e}")
try:
    elem=browser.find_element(By.LINK_TEXT,"Buy Books")
    print(len(browser.find_elements(By.LINK_TEXT,"Buy Books")))
    elem.click()
except Exception as e:
    print(f"error: {e}")
time.sleep(10)
links=browser.find_elements(By.LINK_TEXT,"Coding with Minecraft")
for link in links:
    if link.get_attribute("href") =="https://www.nostarch.com/codingwithminecraft":
        link.click()
        time.sleep(60)
        break

input("nothing yet?? ")