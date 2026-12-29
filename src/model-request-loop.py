import requests
import json

closing_message = "\napp: goodbye :)"

# Take a prompt as user input, IF the prompt is not "quit" then call ollama model for response, else quit
def chat():
    print("app: Enter your prompt...")
    prompt = input("user: ")
    while prompt.lower().strip() != "quit":
        print("app: " + ollama_request(prompt))
        prompt = input("user: ")

# Handles requests/ responses to/from Ollama
def ollama_request(prompt):
    url = "http://localhost:11434/api/generate"
    json_data = {
        "model": "qwen3.5:2b",
        "prompt": prompt,
        "stream": False, # streaming returns multiple pieces of json in the `response`
        "think": False # thinking takes longer, but still returns a regular response
    }
    response_json = requests.post(url, json=json_data) # request Ollama API
    response_data = json.loads(response_json.text) # convert JSON to python dict
    status_code = response_json.status_code
    if status_code != 200:
        print("API Error " + str(status_code) + ": " + response_data["error"])
        raise error
    model_response = response_data["response"] # extract model response from dict
    return model_response

class error(Exception):
    pass

# Main app
try:
    chat()
except KeyboardInterrupt:
    print(closing_message)
except EOFError:
    print(closing_message)
except error:
    print(closing_message)
except requests.ConnectionError:
    print("API Error: Ollama API is not reachable.")
    print(closing_message)
else:
    print(closing_message)
