from ollama import chat

response = chat(
    model="phi3",
    messages=[
        {
            "role": "user",
            "content": """
Classify this support ticket.

Ticket:
I cannot login to my account and password reset is not working.

Return:

Category:
Priority:
Sentiment:
Assigned Team:
"""
        }
    ]
)

print(response["message"]["content"])