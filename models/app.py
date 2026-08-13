import os
import openai

client = openai.OpenAI(base_url="http://localhost:8000/v3", api_key="unused")

stream = client.chat.completions.create(
    model="OpenVINO/Qwen3-8B-int4-ov",
    messages=[
        {
            "role":"system"
            "content":(
                "Do not show reasoning. Only returm the final answer."
            ),
        },
        {"role":"user", "content": "What is OpenVINO model server?"},
    ],
    max_tokens=100,
    stream=True,
)

for chunk in stream:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="", flush=True)