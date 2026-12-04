import json
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()

PRODUCTS = [
    {"name": "Boat Headphones", "price": 450, "category": "headphones"},
    {"name": "Sony Headphones", "price": 900, "category": "headphones"},
    {"name": "USB Cable", "price": 100, "category": "cables"},
]

def search_products(category, max_price=None):
    return [
        p for p in PRODUCTS
        if p["category"] == category
        and (max_price is None or p["price"] <= max_price)
    ]

TOOLS = [{
    "name": "search_products",
    "description": "Store mein products dhoondo",
    "input_schema": {
        "type": "object",
        "properties": {
            "category": {"type": "string"},
            "max_price": {"type": "number"},
        },
        "required": ["category"],
    },
}]

def reply(text):
    messages = [{"role": "user", "content": text}]
    while True:
        r = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=1000,
            system="Tum friendly shopping assistant ho. Urdu/English dono mein jawab do.",
            tools=TOOLS,
            messages=messages,
        )
        if r.stop_reason != "tool_use":
            return "".join(b.text for b in r.content if b.type == "text")
        messages.append({"role": "assistant", "content": r.content})
        results = []
        for b in r.content:
            if b.type == "tool_use":
                out = search_products(**b.input)
                results.append({
                    "type": "tool_result",
                    "tool_use_id": b.id,
                    "content": json.dumps(out),
                })
        messages.append({"role": "user", "content": results})
