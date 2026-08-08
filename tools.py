"""
Ye file agent ke "tools" define karti hai.
Har tool ek normal Python function hai jo LLM ki taraf se call hota hai.
"""

import datetime
import math


def calculator(expression: str) -> str:
    """Simple math expression ko safely evaluate karta hai."""
    try:
        # sirf safe math operations allow karte hain (security ke liye)
        allowed = {"__builtins__": {}, "math": math}
        result = eval(expression, allowed)
        return str(result)
    except Exception as e:
        return f"Error: {e}"


def get_current_time() -> str:
    """Current date aur time return karta hai."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def word_counter(text: str) -> str:
    """Diye gaye text mein words aur characters count karta hai."""
    words = len(text.split())
    chars = len(text)
    return f"Words: {words}, Characters: {chars}"


# Ye dictionary agent ko batata hai ki tool ka naam call hone par
# kaunsa actual Python function chalana hai.
AVAILABLE_TOOLS = {
    "calculator": calculator,
    "get_current_time": get_current_time,
    "word_counter": word_counter,
}

# Ye "schema" hai jo Claude ko bhejte hain taaki use pata chale
# ki har tool kya karta hai aur kaunse arguments chahiye.
TOOL_SCHEMAS = [
    {
        "name": "calculator",
        "description": "Math expressions ko evaluate karta hai, jaise '15 * 7' ya 'math.sqrt(49)'.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Evaluate karne wala math expression",
                }
            },
            "required": ["expression"],
        },
    },
    {
        "name": "get_current_time",
        "description": "Current date aur time return karta hai.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "word_counter",
        "description": "Kisi text ke words aur characters count karta hai.",
        "input_schema": {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "Jis text ko count karna hai",
                }
            },
            "required": ["text"],
        },
    },
]
