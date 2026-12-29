import requests
import json

url = "http://localhost:11434/api/generate"
json_data = {
    "model": "qwen3.5:2b",
    "prompt": "Tell me a joke",
    "stream": False,
    "think": False
}

response = requests.post("http://localhost:11434/api/generate", json=json_data)
# print(response.text)
response = json.loads(response.text)
model_response = response["response"]
print(model_response)
# print(response)
