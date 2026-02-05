import os
from azure.ai.inference import ChatCompletionsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://models.inference.ai.azure.com"
token = os.environ["GITHUB_TOKEN"]

client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

try:
    model_info = client.get_model_info("DeepSeek-R1")
    print("DeepSeek-R1 found!")
except Exception as e:
    print(f"DeepSeek-R1 check failed: {e}")

# Try to list models? 
# The ChatCompletionsClient might not have list_models.
# We can try a simple completion with "DeepSeek-R1" to see if it works.

try:
    response = client.complete(
        messages=[{"role": "user", "content": "test"}],
        model="DeepSeek-R1"
    )
    print("DeepSeek-R1 works!")
except Exception as e:
    print(f"DeepSeek-R1 failed: {e}")
