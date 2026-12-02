# Day 2 – Smart Canteen Order Agent

## Project Overview

This project is a simple Agentic AI application built using Python and Groq.

The agent helps users check a college canteen menu, select food items, calculate the order total, and prepare an order summary.

## Objective

To understand how an AI agent uses Python functions as tools to perform tasks instead of only generating text.

## Technologies Used

- Python
- Groq API
- LLM Tool Calling
- JSON

## Features

1. Displays the canteen menu and prices.
2. Understands user requests in natural language.
3. Selects the appropriate Python function.
4. Calculates the total price of an order.
5. Maintains conversation history during the session.
6. Prepares an order summary without placing a real order.

## How It Works

1. The user enters a request.
2. The AI understands the request.
3. The AI selects a suitable tool.
4. Python executes the selected function.
5. The function returns the result to the AI.
6. The AI explains the result to the user.

## Project Structure

```text
day-2/
├── task.py
└── README.md
```

## Installation

Install the required library:

```bash
pip install groq
```

Set the Groq API key as an environment variable.

For Windows PowerShell:

```powershell
$env:GROQ_API_KEY="your_api_key"
```

Run the application:

```bash
python task.py
```

## Sample Input

```text
I want 2 veg burgers and 1 eggless cake.
```

## Sample Output

```text
Order Summary

Veg Burger: 2 x 80 = 160
Eggless Cake: 1 x 120 = 120

Total: 280

Status: Order summary prepared, not placed.
```

## Learning Outcomes

- Understanding AI agents
- Using function calling
- Connecting an LLM with Python functions
- Working with JSON
- Understanding the agent execution loop
- Maintaining conversation history

## Future Improvements

- Add more menu items.
- Add an order confirmation step.
- Store order history in a database.
- Build a simple web interface.

## Conclusion

This project demonstrates how an AI agent can use external tools to perform useful tasks. It is a beginner-friendly introduction to building agentic AI applications.
