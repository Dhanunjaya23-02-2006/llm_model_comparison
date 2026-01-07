import os
from openai import OpenAI

def chatgpt_response(prompt: str) -> str:
    api_key = os.getenv("OPENAI_KEY")

    if not api_key:
        return "OPENAI_KEY not found"

    client = OpenAI(api_key=api_key)

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"