# 1
# input là ds các sv, trong đó mỗi sv có các thông tin như **id**, **name** và **status**
# output là ds các sinh viên có trạng thái **"active"**. Kết quả trả về gồm **message** và **data**
# nếu không có sinh viên đang học thì trả về `"message": "Không có sv đang học"` và `"data": []`
# sv được xác định là đang học khi trường **status** có giá trị bằng **"active"**
# các bước
# nhận yêu cầu **GET /students/active** từ client
# duyệt qua ds sv
# lọc các ssv có **status == "active"**
# nếu có dữ liệu, trả về **message** và ds sv đang học
# nếu ko có dữ liệu, trả về **message** tb ko có sv đang học và **data** là mảng rỗng

# 2
from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_students():
    active_students = []
    for s in students:
        if s["status"] == "active":
            active_students.append(s)

    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return  {
    "message": "Danh sách sinh viên đang học",
    "data": active_students
}