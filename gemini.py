import os
import requests

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
URL = "https://api.groq.com/openai/v1/chat/completions"


def generate_questions(topic, n=10):
    prompt = f"""
Generate {n} interview questions for the topic "{topic}".
Return only the questions as a numbered list.
"""

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": "You are an expert technical interviewer."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 300
    }

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.post(URL, json=payload, headers=headers)
    response.raise_for_status()

    text = response.json()["choices"][0]["message"]["content"]

    # Convert numbered text into Python list
    questions = []
    for line in text.split("\n"):
        line = line.strip()
        if line and line[0].isdigit():
            questions.append(line.split(".", 1)[1].strip())

    return questions
