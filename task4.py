#Task 4: Create a prompt template and test variations using the same model.

from transformers import pipeline  

generator = pipeline("text-generation" , model="distilgpt2")

template = "Write a short paragraph about {topic} in the style of {style}."

# Define different variations
variations = [
    {"topic": "Artificial Intelligence", "style": "a news article"},
    {"topic": "Climate Change", "style": "a motivational speech"},
    {"topic": "Space Exploration", "style": "a scientific paper"},
]

# Generate text for each variation
for var in variations:
    prompt = template.format(**var)  # Fill in template
    output = generator(prompt, max_length=60, num_return_sequences=1, truncation=True)
    
    print(f"\nPrompt: {prompt}")
    print("Generated Text:", output[0]['generated_text'])
