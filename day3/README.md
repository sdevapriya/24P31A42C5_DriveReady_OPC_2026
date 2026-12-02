# Day 3 – Smart Canteen Customer Support Agent

## Project Overview

This project is a continuation of Day 2's Smart Canteen Order Agent.

The objective is to improve the AI assistant's prompt and evaluate its responses using customer questions.

## Business

Smart College Canteen is a college food service that serves students and staff.

The AI assistant helps customers with menu information, prices, and basic canteen-related queries.

## Technologies Used

- Python
- Groq API
- Large Language Models
- Prompt Engineering
- CSV
- Automated Testing

## Features

1. Business-specific SYSTEM prompt.
2. Baseline and improved prompt comparison.
3. Automated evaluation using 10 customer questions.
4. Pass rate calculation.
5. Temperature experiment at 1.0.
6. Basic customer support chatbot.

## Project Structure

```text
day-3/
├── task.py
├── tests.csv
└── README.md
```

## Installation

Install the required library:

```bash
pip install groq
```

Set the Groq API key.

For Windows PowerShell:

```powershell
$env:GROQ_API_KEY="your_api_key"
```

Run the program:

```bash
python task.py
```

## How to Run the Tests

Select option 1 to test the baseline prompt.

Select option 2 to test the improved prompt.

Select option 3 to compare the baseline and improved prompts.

Select option 4 to run the temperature experiment.

Select option 5 to chat with the agent.

## Pass Rate Formula

Pass Rate = (Number of Passed Tests / Total Number of Tests) × 100

For example, if 8 out of 10 tests pass:

Pass Rate = (8 / 10) × 100 = 80%

## Prompt Improvement

The baseline prompt contains basic instructions.

The improved prompt adds specific rules about:
- Exact menu item names
- Exact prices
- Unsupported menu items
- Missing information
- Unrelated questions

The pass rates are compared to check whether the improvement is useful.

## Temperature Experiment

The improved prompt is tested twice using temperature 1.0.

The pass rates are compared to observe whether the results change.

## Learning Outcomes

- Writing business-specific SYSTEM prompts
- Creating test cases
- Evaluating AI responses
- Calculating pass rates
- Comparing prompt versions
- Understanding temperature and response variability
- Identifying whether a task needs code, an LLM, or an agent

## Conclusion

This project demonstrates how prompt engineering and testing can improve an AI assistant's reliability. It also introduces basic evaluation methods for AI applications.
