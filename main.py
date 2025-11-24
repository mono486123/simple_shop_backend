from fastapi import FastAPI

app = FastAPI()

# 後端「假資料庫」
books = [
    {"id": 1, "title": "JavaScript 入門", "author": "小明", "price": 350},
    {"id": 2, "title": "Python 從零開始", "author": "小華", "price": 420},
    {"id": 3, "title": "HTML + CSS 網頁製作", "author": "小美", "price": 280}
]

@app.get("/books")
def get_books():
    return books
