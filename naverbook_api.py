# 100개
import urllib.parse
import urllib.request
import json
import mysql.connector

# API KEY
client_id = 'Txo0UFE1r5RkbGq0VWR1'
client_secret = 'ICVisF7JdW'

# 검색어
searchText = urllib.parse.quote('크리스마스')

url = 'https://openapi.naver.com/v1/search/book.json?query=' + searchText + '&display=100'
request = urllib.request.Request(url) # 네이버 API 요청 준비
request.add_header("X-Naver-Client-id", client_id) # 인증 헤더 추가
request.add_header("X-Naver-Client-secret", client_secret) # 인증 헤더 추가

response = urllib.request.urlopen(request) # 네이버 API 호출
response_body = response.read() # 실제 응답 데이터
response_body = json.loads(response_body) # JSON -> 파이썬 Dict 변환

book_list = response_body['items']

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
cursor.close()
connection.close()