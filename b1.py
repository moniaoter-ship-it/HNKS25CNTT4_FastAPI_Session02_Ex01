from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

# Sai vì Endpoint chưa chuẩn REST, trả về String thay vì JSON.
@app.get("/students")
def get_students():
    return students