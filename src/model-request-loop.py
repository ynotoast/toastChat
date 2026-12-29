import requests
import json

closing_message = "\napp: goodbye :)"

# Take a prompt as user input, IF the prompt is not "quit" then call ollama model for response, else quit
def chat():
    print("app: Enter your prompt...")
    prompt = input("user: ")
    while prompt.lower().strip() != "quit":
        print(ollama_request(prompt))
        prompt = input("user: ")

# Handles requests/ responses to/from Ollama
def ollama_request(prompt):
    url = "http://localhost:11434/api/generate"
    json_data = {
        "model": "qwen3.5:2b",
        "prompt": prompt,
        "stream": False,
        "think": False
    }
    response = requests.post(url, json=json_data)
    response_text = json.loads(response.text) # fetch response text
    model_response = response_text["response"] # extract model response
    return model_response

# Main app
try:
    chat()
except KeyboardInterrupt:
    print(closing_message)
except EOFError:
    print(closing_message)
else:
    print(closing_message)
