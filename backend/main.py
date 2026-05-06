from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Chao mung ban den voi Ebook2LateX!"}


# Bài tập 10a: Nhận số qua thanh địa chỉ, nhân với 10
@app.get("/api/multiply/{number}")
def multiply(number: int):
    """
    Nhận một số từ URL path, nhân với 10 và trả kết quả.
    Ví dụ: http://localhost:8000/api/multiply/5 → {"result": 50}
    """
    result = number * 10
    return {"number": number, "result": result}


# Bài tập 10b: Nhận brand và size, trả thông báo
@app.get("/api/shoes/{brand}/{size}")
def buy_shoes(brand: str, size: int):
    """
    Nhận brand (hiệu) và size (kích thước) giày, trả thông báo xác nhận.
    Ví dụ: http://localhost:8000/api/shoes/Nike/42
    → {"message": "Bạn muốn mua giày Nike kích thước 42 đúng không?"}
    """
    message = f"Bạn muốn mua giày {brand} kích thước {size} đúng không?"
    return {"message": message}
