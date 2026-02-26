from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import User, Feedback

app = FastAPI()

#Задание 1.2
@app.get("/")
def get_html_page():
    return FileResponse("index.html")

# Задание 1.3*
@app.post("/calculate")
def calculate_sum(num1: float, num2: float):
    return {"result": num1 + num2}
#Задание 1.4
my_user = User(name="Ваше Имя и Фамилия", id=1)

@app.get("/users")
def get_users():
    return my_user.model_dump(exclude_none=True)

#Задание 1.5*
@app.post("/user")
def create_user(user: User):
    is_adult = user.age is not None and user.age >= 18
    response_data = user.model_dump(exclude_none=True)
    response_data["is_adult"] = is_adult
    return response_data

# Задание 2.1, 2.2*
feedbacks = []
@app.post("/feedback")
def submit_feedback(feedback: Feedback):
    feedbacks.append(feedback.model_dump(exclude_none=True))
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
