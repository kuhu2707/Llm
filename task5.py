# Task 5: Create a python program that takes input from the user and provides an AI response it must be conversation type flow.

from transformers import pipeline  

# Load a text generation model
generator = pipeline("text-generation", model="distilgpt2")
# Conversation loop
while True:
    user_input = input("You: ")
    
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("AI: Goodbye!")
        break

    # Add context to keep it conversational
    prompt = f"Human: {user_input}\nAI:"
    
    response = generator(prompt, max_length=80, num_return_sequences=1, truncation=True)
    reply = response[0]['generated_text'].split("AI:")[-1].strip()

    print("AI:", reply)
