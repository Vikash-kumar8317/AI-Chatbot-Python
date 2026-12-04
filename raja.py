import requests
import gradio as gr

url = "http://localhost:11434/api/generate"

# Website chatbot
def web_chat(question, history):

    data = {
        "model": "qwen2.5:0.5b",
        "prompt": question,
        "stream": False
    }

    response = requests.post(url, json=data, timeout=120)
    answer = response.json()

    return answer.get("response", "Error")


# Public URL
app = gr.ChatInterface(
    fn=web_chat,
    title="Vikash AI Chatbot"
)

app.launch(
    share=True,
    prevent_thread_lock=True
)


# Terminal chatbot
while True:

    question = input("You: ")

    if question.lower().strip() == "exit":
        break

    data = {
        "model": "qwen2.5:0.5b",
        "prompt": question,
        "stream": False
    }

    response = requests.post(url, json=data, timeout=120)

    answer = response.json()

    print("AI:", answer.get("response", "Error"))

app.close()