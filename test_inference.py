from huggingface_hub import InferenceClient 
import textwrap

# ⚠️ Put your real Hugging Face token here
HF_TOKEN = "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"

# Initialize InferenceClient
client = InferenceClient(model="mistralai/Mistral-7B-Instruct-v0.2", token=HF_TOKEN)

def get_ai_response(messages):
    response = client.chat_completion(messages=messages)
    return textwrap.fill(response.choices[0].message["content"].strip())


