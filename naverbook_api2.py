# 단건 5000
import urllib.parse
import urllib.request
import json
import mysql.connector
from datetime import datetime

# API KEY
client_id = 'Txo0UFE1r5RkbGq0VWR1'
client_secret = 'ICVisF7JdW'

# 검색어
searchText = urllib.parse.quote('크리스마스')

url = 'https://openapi.naver.com/v1/search/book.json?query=' + searchText + '&display=1' # 전체 정보를 가져오기 전에 total 먼저 확인

request = urllib.request.Request(url) # 네이버 API 요청 준비
request.add_header("X-Naver-Client-id", client_id) # 인증 헤더 추가
request.add_header("X-Naver-Client-secret", client_secret) # 인증 헤더 추가

response = urllib.request.urlopen(request) # 네이버 API 호출
response_body = response.read() # 실제 응답 데이터
response_body = json.loads(response_body) # JSON -> 파이썬 Dict 변환

total_count = response_body['total']    # 전체 검색 결과 개수 확인
start_num = 1                           # start 파라미터 초기화
loop_count = total_count // 100 + 1     # 100개씩 끊어서 몇 번 반복할지 계산
book_list = []                          # 모든 책 데이터를 누적할 리스트

# 전체 데이터를 가져오기 위한 반복문
for i in range(loop_count) :
    url = 'https://openapi.naver.com/v1/search/book.json?query=' + searchText + '&display=100&start=' + str(start_num) 
    request = urllib.request.Request(url) # 네이버 API 요청 준비
    request.add_header("X-Naver-Client-id", client_id)          # 인증 헤더 추가
    request.add_header("X-Naver-Client-secret", client_secret)  # 인증 헤더 추가
    
    response = urllib.request.urlopen(request) # 네이버 API 호출
    response_body = response.read() # 실제 응답 데이터
    response_body = json.loads(response_body) # JSON -> 파이썬 Dict 변환

    book_list += response_body['items'] # 기존 리스트에 이어붙임
    start_num += 100                    # 다음 구간 요청 (start + 1, 101, 201,...)
    
    # 네이버 api_start 최대값 1000
    if start_num > 1000:
        break
    
# db 연결 개체 생성
connection = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '1234',
    database = 'bookdb'
)

cursor = connection.cursor() # SQL 실행 담당 객체 cursor 생성

sql = "INSERT INTO naver_book (book_title, book_image, author, publisher, isbn, book_description, pub_date) values (%s,%s,%s,%s,%s,%s,%s)"

    
for book_info in book_list:
    pub_str = book_info.get('pubdate', '')
    
    if pub_str :
        pub_date = datetime.strptime(pub_str,'%Y%m%d').date()
    else:
        pub_date = None
        
    values = (
        book_info['title'],
        book_info['image'],
        book_info['author'],
        book_info['publisher'],
        book_info['isbn'],
        book_info['description'],
        book_info['pubdate'],
    )
    cursor.execute(sql,values) # SQL 실행

connection.commit() # 실제 DB에 저장

# 커서 및 연결 해제
cursor.close()
connection.close()