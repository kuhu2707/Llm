
from transformers import pipeline
import requests
import os
from dotenv import load_dotenv


load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")

generator = pipeline("text-generation", model="distilgpt2")


headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}

response = requests.get("https://api-inference.huggingface.co/models/distilgpt2", headers=headers)

prompt = "ai will change everything in human ,"

output = generator(prompt, max_length=50, num_return_sequences=1)

print(output[0]["generated_text"])
