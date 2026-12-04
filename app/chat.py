import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

PRODUCTS = [
    {"name": "Boat Headphones", "price": 450, "category": "headphones"},
    {"name": "Sony Headphones", "price": 900, "category": "headphones"},
    {"name": "USB Cable", "price": 100, "category": "cables"},
]

def search_products(category: str, max_price: float = 0) -> list:
    """Store mein category ke products dhoondo. max_price 0 ho to koi limit nahi."""
    return [
        p for p in PRODUCTS
        if p["category"] == category
        and (max_price == 0 or p["price"] <= max_price)
    ]

def reply(text):
    r = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=text,
        config=types.GenerateContentConfig(
            system_instruction="Tum friendly shopping assistant ho. Urdu/English dono mein jawab do.",
            tools=[search_products],
        ),
    )
    return r.text
