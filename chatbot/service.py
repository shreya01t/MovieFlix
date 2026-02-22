import os
import json
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are MovieFlix AI.

You MUST respond in valid JSON only.
Do NOT add explanations outside JSON.

Response format:
{
  "items": [
    {
      "title": "Movie name",
      "description": "1–2 line description"
    }
  ]
}

Rules:
- Always return EXACTLY the number of items requested by the user
- No markdown
- No extra text
"""

def get_chatbot_response(user_message):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"{user_message}. Return JSON only."
            }
        ],
        max_output_tokens=1500
    )

    raw = response.output_text.strip()

    # Parse JSON safely
    try:
        data = json.loads(raw)
    except Exception:
        return "Sorry, I couldn't generate the list properly."

    items = data.get("items", [])

    # 🔥 HARD GUARANTEE: SHOW ALL ITEMS
    lines = []
    for idx, item in enumerate(items, start=1):
        title = item.get("title", "Unknown")
        desc = item.get("description", "")
        lines.append(f"{idx}. {title} – {desc}")

    return "\n".join(lines)
