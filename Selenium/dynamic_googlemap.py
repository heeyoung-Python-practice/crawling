from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys 
import time

path = 'chromedriver.exe'
service = webdriver.chrome.service.Service(path)    
driver= webdriver.Chrome(service=service)  

driver.get("https://google.com/maps")
time.sleep(1)

search_box = driver.find_element(By.ID, 'searchboxinput')    
search_box.send_keys('플레이데이터 G밸리캠퍼스')               
search_box.send_keys(Keys.RETURN)                   
time.sleep(1)

address = driver.find_element(By.CLASS_NAME,"Io6YTe.fontBodyMedium.kR99db.fdkmkc ").text
playtime = driver.find_element(By.CLASS_NAME,"ZDu9vd").text
website = driver.find_element(By.CLASS_NAME,"rogA2c.ITvuef").text
phone = driver.find_element(By.CSS_SELECTOR,"button[data-item-id^='phone']").get_attribute("data-item-id")
pluscode = driver.find_element(By.CSS_SELECTOR,"button[data-item-id^='oloc']").get_attribute("aria-label")

print(address)
print(playtime)
print(website)
print(phone)
print(pluscode)

time.sleep(1)
driver.quit()