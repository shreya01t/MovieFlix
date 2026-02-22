# import os
# from openai import OpenAI

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def get_chatbot_response(user_message):
#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[
#             {"role": "system", "content": "You are a helpful movie recommendation assistant."},
#             {"role": "user", "content": user_message}
#         ]
#     )
#     return response.choices[0].message.content
# import os
# from openai import OpenAI

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def get_chatbot_response(user_message):
#     try:
#         response = client.responses.create(
#             model="gpt-4.1-mini",
#             input=user_message
#         )

#         return response.output_text

#     except Exception as e:
#         print("CHATBOT API ERROR:", e)
#         return "Sorry, I am unable to respond right now."
import os
from openai import OpenAI

def get_chatbot_response(user_message):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return "API key not configured on server."

    try:
        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=user_message
        )

        return response.output_text

    except Exception as e:
        # THIS PRINT IS VERY IMPORTANT
        print("OPENAI BACKEND ERROR >>>", e)
        raise e   # let Flask show real error



