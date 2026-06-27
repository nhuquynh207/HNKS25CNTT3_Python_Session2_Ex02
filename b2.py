# Endpoint hiện tại là /student vì được khai báo bằng @app.get("/student").

# Khi gọi GET /students sẽ bị lỗi 404 Not Found vì trong source code
# không tồn tại endpoint /students.

# Endpoint /student chưa phù hợp vì API dùng để lấy danh sách sinh viên,
# theo quy ước REST nên nên dùng danh từ số nhiều là /students.

# Dòng return students[0] chỉ trả về sinh viên đầu tiên,
# không đáp ứng yêu cầu trả về toàn bộ danh sách sinh viên.

# API đúng theo yêu cầu khách hàng nên có đường dẫn:
# GET /students

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():

    return students