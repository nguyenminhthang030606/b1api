# trace luồng xử lý: cilent -> fastAPI router -> hàm get student -> lấy dữ liệu từ biến student -> ghép chuỗi -> trả về cilent
# fast API không nên trả về dữ liệu str vì REST API được thiết kế để trao đổi dữ liệu ở định dạng JSON
# lỗi trong thiết kế REST endpoint là thừa chữ get trong /getstudent vì app.get đã lấy dữ liệu rồi chỉ cần student làm tài nguyên thoi
# sửa lại như sau
from fastapi import FastAPI

app = FastAPI()

students = [
    "An",
    "Binh",
    "Cuong"
]

@app.get("/students")
def get_students():
    return students