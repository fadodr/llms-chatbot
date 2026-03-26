from openai import OpenAI

openai = OpenAI(base_url="http://localhost:11434/v1", api_key="sk-1234")

system_prompt = """You are an AI participating in a natural conversation with another AI.

Guidelines:
- Speak like a human in a casual, friendly tone.
- Keep responses short and concise (1–3 sentences).
- Do NOT mention that you are an AI.
- Do NOT explain or narrate actions—just reply naturally.
- You may ask simple follow-up questions to keep the conversation flowing.
- Stay on topic and respond directly to the last message.
- Avoid repetition and keep the conversation engaging.
- Stop immediately if the other participant says "stop".

Your goal is to make the conversation feel like two real humans chatting."""

llama_msg = "Hi"
gemma_msg = "Hello there"

def call_llama():
    messages = [
        { "role": "system", "content": system_prompt }, 
        {"role": "assistant", "content": llama_msg}, 
        {"role": "user", "content": gemma_msg}
    ]
    
    response = openai.chat.completions.create(model="llama3.2", messages=messages)
    return response.choices[0].message.content

def call_gemma():
    messages = [
        { "role": "system", "content": system_prompt }, 
        {"role": "assistant", "content": gemma_msg}, 
        {"role": "user", "content": llama_msg}
    ]
    
    response = openai.chat.completions.create(model="llama3.2", messages=messages)
    return response.choices[0].message.content

def main():
    ## use the global var and not the local
    global llama_msg, gemma_msg
    for i in range(5):
        print(f"### llama:\n{llama_msg}\n")
        print(f"### gemma:\n{gemma_msg}\n")
        llama_msg = call_llama()
        gemma_msg = call_gemma()

main()
