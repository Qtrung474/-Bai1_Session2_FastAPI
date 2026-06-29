# 1. Trace luồng xử lý khi gọi /getStudents:
# - Client gửi request HTTP GET đến endpoint /getStudents.
# - FastAPI điều hướng request vào hàm get_students().
# - Bên trong hàm, str(students) ép kiểu list thành chuỗi "['An', 'Binh', 'Cuong']".
# - Chuỗi này bị nối với "Danh sach sinh vien: ", tạo thành một văn bản nguyên khối.
# - FastAPI tự động bọc chuỗi này thành JSON string để trả về. Frontend nhận string nên không thể loop/map để render.
# 2. Tại sao không nên trả về string trong API JSON:
# - Frontend cần nhận dữ liệu có cấu trúc (như array/list) để tự động render ra giao diện.
# - Trả về string ép frontend phải dùng thủ thuật cắt chuỗi thủ công, rất dễ gây lỗi khi dữ liệu thay đổi.
# - FastAPI có sẵn cơ chế tự động parse các kiểu dữ liệu như list, dict sang JSON chuẩn, nối chuỗi sẽ làm mất tính năng này.
# 3. Lỗi thiết kế REST endpoint (naming convention):
# - RESTful quy định endpoint dùng để định danh tài nguyên (resource) nên phải là danh từ, không chứa động từ như "get".
# - Hành động tương tác đã được thể hiện rõ qua HTTP method GET. Vì vậy endpoint chỉ cần dùng "/students".
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return students