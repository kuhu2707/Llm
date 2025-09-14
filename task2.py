# Task 2: Use Hugging Face pipeline to generate text from a prompt using transformers.

from transformers import pipeline

import utils.transport
import utils.session
generator = pipeline("text-generation", model="distilgpt2")

prompt = "AI will change the futur of"

result = generator(prompt, max_length=50, num_return_sequences=1)

print(result[0]['generated_text'])