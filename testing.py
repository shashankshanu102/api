from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()  # creating an instance of FastAPI

user_db = {
    1: {"name": "John Doe", 'age': 30},
    2: {"name": "Jane Smith", 'age': 25},
    3: {"name": "Alice Johnson", 'age': 28}
}

class User(BaseModel):
    name: str
    age: int

@app.put("/user_db/data/v1/update/{user_id}")  # endpoint to update user data
def user_update(user_id: int, user: User):
    if user_id in user_db:
        user_db[user_id].update(user.dict())
        return {"message": "User updated successfully", "user": user_db[user_id]}
    else:
        return {"message": "User not found"}

@app.delete("/user_db/data/v1/delete/{user_id}")  # endpoint to delete a user
def delete_user(user_id: int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully"}

@app.get("/")  # root endpoint
def read_root():
    return {"message": "Welcome to the API"}