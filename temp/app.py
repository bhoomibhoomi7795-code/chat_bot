import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage, AssistantMessage
from azure.core.credentials import AzureKeyCredential

endpoint = "https://models.github.ai/inference"
model = "gpt-4o-mini"
token = os.environ["GITHUB_TOKEN"]

client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

# Conversation history
messages = [SystemMessage("You need to reply in kannada")]

print("Chatbot ready! Type 'quit' or 'exit' to end the conversation.\n")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() in ["quit", "exit"]:
        print("Goodbye!")
        break
    
    if not user_input:
        continue
    
    messages.append(UserMessage(user_input))
    
    response = client.complete(
        messages=messages,
        temperature=1.0,
        top_p=1.0,
        max_tokens=1000,
        model=model
    )
    
    assistant_reply = response.choices[0].message.content
    messages.append(AssistantMessage(assistant_reply))
    
    print(f"\nAssistant: {assistant_reply}\n")

