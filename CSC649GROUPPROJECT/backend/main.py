
import os
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from CSC649GROUPPROJECT.backend.rag.faq_rag import retrieve_faqs
from CSC649GROUPPROJECT.backend.menu_retrieval import retrieve_menu_items


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

load_dotenv(PROJECT_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

groq_client = (
    Groq(api_key=GROQ_API_KEY)
    if GROQ_API_KEY
    else None
)

GROQ_MODEL = "openai/gpt-oss-20b"


# ==========================================
# 2. FASTAPI CONFIGURATION
# ==========================================

app = FastAPI(
    title="Restaurant Menu Recommendation Chatbot",
    description="Backend API for CSC649 Group Assignment",
    version="1.0.0"
)


# ==========================================
# 3. CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# 4. REQUEST MODEL
# ==========================================

class ChatRequest(BaseModel):
    message: str


# ==========================================
# 5. HOME
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Restaurant Menu Recommendation Chatbot Backend is running!"
    }


# ==========================================
# 6. HEALTH CHECK
# ==========================================

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# ==========================================
# 7. GET RESTAURANT MENU
# ==========================================

@app.get("/menu")
def get_menu():

    csv_path = BASE_DIR / "data" / "restaurant_menu.csv"

    menu = pd.read_csv(csv_path)

    return menu.to_dict(orient="records")


# ==========================================
# 8. GENERATE RESPONSE USING GROQ
# ==========================================


def generate_llm_response(question, faqs, menu_items):

    # ======================================
    # 1. PREPARE FAQ CONTEXT
    # ======================================

    faq_context = ""

    for index, faq in enumerate(faqs, start=1):

        faq_context += (
            f"\nFAQ {index}\n"
            f"Question: {faq['question']}\n"
            f"Answer: {faq['answer']}\n"
        )

    # ======================================
    # 2. PREPARE MENU CONTEXT
    # ======================================

    menu_context = ""

    for item in menu_items:

        menu_context += (
            f"\nFood ID: {item['food_id']}\n"
            f"Food: {item['food_name']}\n"
            f"Category: {item['category']}\n"
            f"Price: RM{item['price_RM']:.2f}\n"
            f"Ingredients: {item['ingredients']}\n"
            f"Description: {item['description']}\n"
            f"Spicy level: {item['spicy_level']}\n"
            f"Dietary type: {item['dietary_type']}\n"
        )

    # ======================================
    # 3. SYSTEM INSTRUCTIONS
    # ======================================

    system_prompt = """
    You are a friendly restaurant menu recommendation assistant.

    Answer the user's question using the provided FAQ and menu data.

    Rules:
    1. Only recommend food items found in the provided menu data.
    2. Always use the exact prices provided.
    3. Respect the user's budget.
    4. Respect vegetarian and spicy preferences.
    5. Do not invent ingredients or restaurant information.
    6. If information is unavailable, say so honestly.
    7. Give clear and concise recommendations.
    8. You may use FAQ information to answer general restaurant questions.
    9. Always provide a complete answer.
    10. Never stop halfway through a list or table.
    11. Include all matching menu items provided in the context.
    12. Keep the answer concise but complete.
    13. When users ask for food recommendations, do not recommend drinks.
    14.When users ask for non-spicy food, prioritise actual food dishes.
    15. Only recommend drinks when the user explicitly asks for drinks.
    16. Do not include items that do not match the user's request.
    """

    # ======================================
    # 4. SEND REQUEST TO GROQ
    # ======================================

    completion = groq_client.chat.completions.create(

        model=GROQ_MODEL,

        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": (
                    f"FAQ CONTEXT:\n{faq_context}\n\n"
                    f"AVAILABLE MENU ITEMS:\n{menu_context}\n\n"
                    f"USER QUESTION:\n{question}"
                )
            }
        ],

        temperature=0.3,
        max_completion_tokens=1000
    )

    return completion.choices[0].message.content


# ==========================================
# 9. CHAT ENDPOINT
# ==========================================


@app.post("/chat")
def chat(request: ChatRequest):

    user_message = request.message.strip()

    if not user_message:
        return {
            "reply": "Please enter a question."
        }

    if groq_client is None:
        return {
            "reply": "Groq API key is missing. Please check your .env file."
        }

    try:

        # Retrieve FAQ information
        faqs = retrieve_faqs(user_message)

        # Retrieve menu information
        menu_items = retrieve_menu_items(user_message)

        # Generate response using Groq
        answer = generate_llm_response(
            user_message,
            faqs,
            menu_items
        )

        return {
            "reply": answer,
            "matched_question": (
                faqs[0]["question"] if faqs else None
            ),
            "menu_items_found": len(menu_items)
        }

    except Exception as error:

        print("CHATBOT ERROR:", error)

        return {
            "reply": "Sorry, something went wrong while processing your question."
        }
