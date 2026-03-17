import requests
import gradio as gr
import json

url = "http://localhost:11434/api/generate"

headers = {
    "content-type": "application/json"
}

history = []

#backend
def generate_response(prompt):
    history.append(prompt)

    final_prompt = "\n".join(history)
    data = {
        "model": "codeagent",
        "prompt": final_prompt,
        "stream": False
    }
    response = requests.post(url, headers = headers, data = json.dumps(data))

    if response.status_code == 200:
        response = response.text
        data = json.loads(response)
        actual_respnse = data['response']
        return actual_respnse

    else:
        print(f"Error: {response['text']}")


#frontend
interface =gr.Interface(
    fn = generate_response,
    inputs = gr.Textbox(lines = 5, placeholder = "Enter your prompt to generate code"),
    outputs = "text"
)

interface.launch()

