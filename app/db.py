# app/db.py
import os
import pymysql
from dotenv import load_dotenv

# .env 파일 읽기
load_dotenv()

def get_conn():
    """
    MySQL 데이터베이스 연결을 반환
    """
    return pymysql.connect(
        host=os.getenv("DB_HOST"),        # DB 호스트
        user=os.getenv("DB_USER"),        # DB 사용자
        password=os.getenv("DB_PASS"),    # DB 비밀번호
        database=os.getenv("DB_NAME"),    # DB 이름
        charset="utf8mb4",                # 문자셋
        cursorclass=pymysql.cursors.DictCursor,  # 딕셔너리 형태로 반환
        autocommit=True                    # 자동 커밋
    )
