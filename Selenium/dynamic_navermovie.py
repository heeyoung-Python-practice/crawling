from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By # 요소 선택용
from selenium.webdriver.common.keys import Keys # 키보드 이벤트
import time


# 1. Chrome 브라우저 실행
path = 'chromedriver.exe'
service = webdriver.chrome.service.Service(path)    # 서비스 객체 생성
driver= webdriver.Chrome(service=service)   # 브라우저 실행

# 2. 네이버 접속 후 '현재상영영화' 검색
driver.get("https://naver.com")
time.sleep(1)

# 2-2. 검색어 입력 및 검색
search_box = driver.find_element(By.ID, 'query')    # 검색입력창 요소
search_box.send_keys('현재상영영화')                # 검색어 입력
search_box.send_keys(Keys.RETURN)                   # Enter 누르기 -> 검색 실행
time.sleep(1)

# 3. 영화 정보 class data_aria
movie_items = driver.find_elements(By.CSS_SELECTOR,'div.data_area')

# 4. 영화 제목 및 상세페이지 링크 검색
for movie_item in movie_items:
    title = movie_item.find_element(By.CSS_SELECTOR,'div.area_text_box > a').text
    link = movie_item.find_element(By.CSS_SELECTOR,'a.img_box').get_attribute('href')
    
    print(f".{title} | 링크:  {link}")

# 5. 브라우저 종료    
driver.quit()