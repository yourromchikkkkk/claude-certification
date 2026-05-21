def add_user_message(messages, text):
    messages.append({
        "role": "user",
        "content": text,
    })
    
def add_assistant_message(messages, text):
    messages.append({
        "role": "assistant",
        "content": text,
    })
    
def chat(anthropic, model, max_tokens, messages, system=None, temperature=0.0, stop_sequences=[]):
    params ={
        "model": model,
        "max_tokens": max_tokens,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences,
    }
    if system:
        params["system"] = system
    response = anthropic.messages.create(**params)
    return response.content[0].text