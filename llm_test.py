import ollama

response = ollama.chat(
    model='llama3.1',
    messages=[
        {'role': 'system', 'content': 'You are an assistant for those with anxiety.'}, #This will need to be adjusted to not be too friendly.
        {'role': 'user', 'content': 'Give me some advice as if I were having a panic attack.'}
    ]
)

print(response['message']['content'])