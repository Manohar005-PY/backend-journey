from fastapi import FastAPI
import json

app = FastAPI()

with open("data.json") as f:
    data = json.load(f)

@app.get("/users")
def get_all_users():
    return data

@app.get("/users/{user_id}")
def get_user(user_id:int):
    for user in data["users"]:
        if user["user_id"] == user_id:
            return user
    return {"error": "User not found"}

@app.post("/users")
def create_users(user:dict):
    data["users"].append(user)
    with open("data.json", "w") as f:
        json.dump(data, f)
    return {"message": "User created successfully"}