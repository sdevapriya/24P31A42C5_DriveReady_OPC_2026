import os
import json
from datetime import date
from groq import Groq

# API key must be stored in an environment variable
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Business catalogue
MENU = {
    "veg burger": 80,
    "paneer pizza": 150,
    "eggless cake": 120,
    "masala dosa": 60,
    "cold coffee": 50
}

# System prompt
SYSTEM_PROMPT = """
You are a helpful college canteen order assistant.

Rules:
1. Help users choose items from the menu.
2. Use get_menu to check available items and prices.
3. Use create_order to calculate the order total.
4. Never invent menu items or prices.
5. Ask for missing item quantities.
6. Do not claim that an order is placed.
   Only prepare an order summary.
7. Be friendly and concise.
"""

# Tool 1: Display the menu
def get_menu():
    """Return the available canteen items and their prices."""
    return MENU


# Tool 2: Calculate the order
def create_order(items):
    """Calculate the total price and prepare an order summary."""

    total = 0
    order_items = []

    for item in items:
        name = item["name"].lower()
        qty = item["qty"]

        if name not in MENU:
            return {"error": f"{name} is not available."}

        if not isinstance(qty, int) or qty <= 0:
            return {"error": "Quantity must be a positive integer."}

        price = MENU[name]
        subtotal = price * qty
        total += subtotal

        order_items.append({
            "name": name,
            "qty": qty,
            "price": price,
            "subtotal": subtotal
        })

    return {
        "items": order_items,
        "total": total,
        "date": str(date.today()),
        "status": "Order summary prepared, not placed."
    }


# Available tools for the AI
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_menu",
            "description": "Get the available menu and prices.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_order",
            "description": "Calculate the total and prepare an order summary.",
            "parameters": {
                "type": "object",
                "properties": {
                    "items": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "name": {"type": "string"},
                                "qty": {"type": "integer"}
                            },
                            "required": ["name", "qty"]
                        }
                    }
                },
                "required": ["items"]
            }
        }
    }
]


# Execute the selected tool
def execute_tool(name, arguments):
    """Run the Python function selected by the AI."""

    if name == "get_menu":
        return get_menu()

    if name == "create_order":
        return create_order(arguments["items"])

    return {"error": "Unknown tool"}


# Agent loop
def run_agent():
    """Run the canteen agent and handle tool calls."""

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("Smart Canteen Agent")
    print("Type 'exit' to stop.")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            print("Agent: Goodbye!")
            break

        messages.append({
            "role": "user",
            "content": user_input
        })

        while True:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                tools=TOOLS,
                tool_choice="auto"
            )

            message = response.choices[0].message

            # If the AI does not request a tool
            if not message.tool_calls:
                print("\nAgent:", message.content)

                messages.append({
                    "role": "assistant",
                    "content": message.content
                })

                break

            # Save the AI's tool request
            messages.append(message)

            # Execute each requested tool
            for tool_call in message.tool_calls:
                tool_name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                result = execute_tool(
                    tool_name,
                    arguments
                )

                # Send the tool result back to the AI
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result)
                })


if __name__ == "__main__":
    run_agent()
