from textxgen.endpoints.chat import ChatEndpoint

def get_chatbot_response(user_message):
    chat = ChatEndpoint()

    messages = [
        {"role": "system", "content": "You are a helpful AI assistant."},
        {"role": "user", "content": user_message},
    ]

    response = chat.chat(
        messages=messages,
        model="grok4.1_fast",
        temperature=0.7,
        max_tokens=100,
    )

    return response
