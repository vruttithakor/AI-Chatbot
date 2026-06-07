from groq import Groq

client = Groq(
    api_key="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"

)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": "What is Python?"
        }
    ]
)

print(response.choices[0].message.content)