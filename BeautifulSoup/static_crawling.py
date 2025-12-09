import requests                     # html 요청
from bs4 import BeautifulSoup       # 정적 페이지 파싱
from urllib.request import urlretrieve                  # url안에 페이지 저장시에 사용
from datetime import datetime       # 날짜

class MusicEntry:
    def __init__(self, title, artist, img_path):
        self.title = title
        self.artist = artist
        self.img_path = img_path
        
    def __repr__(self):
        return f'🎵{self.artist}{self.title} | {self.img_path}'

# 1. Bugs 주간 차트 페이지 요청
response = requests.get('https://music.bugs.co.kr/chart/track/week/total')

# '2. BeautifulSoup으로 html 파싱'
bs = BeautifulSoup(response.text, 'html.parser') # html 분석 객체 생성

print(bs.prettify())

# 3. 리스트 안에 (table.list trackList byChart > tbody > tr)
track_list = bs.select('table.list.trackList.byChart tbody tr')

print(track_list[0])

result_list = []

# 4. 1위부터 30위까지의 순위 데이터 저장
# title = p.title a / artist = p.artist a / image = a.thumbnail img태그의 src속성값
for i, song in enumerate(track_list[:30]):
    title = song.select_one('p.title a').text.strip()   # 제목 추출
    artist = song.select_one('p.artist a').text.strip() # 가수명 추출
    img_src = song.select_one('a.thumbnail img')['src'] # img태그의 src 속성

    filename = f'album_images/{datetime.now().strftime("%y%m%d_%H%M%S")}_{i+1}.jpg' # 이미지 파일명 생성
    
    urlretrieve(img_src, filename) # 이미지 저장
    
    # MusicEntry 객체 생성 후 리스트에 추가
    music_entry = MusicEntry(title,artist,filename)
    result_list.append(music_entry)
    
# 5. 최종 출력
for result in result_list:
    print(result)