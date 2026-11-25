from fastapi import FastAPI
import pandas as pd

app = FastAPI(
    title="Restaurant Menu Recommendation Chatbot",
    description="Backend API for CSC649 Group Assignment",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Restaurant Menu Recommendation Chatbot Backend is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/menu")
def get_menu():
    menu = pd.read_csv("backend/data/restaurant_menu.csv")

    return menu.to_dict(orient="records")