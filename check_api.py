from langchain_openai.chat_models import ChatOpenAI

import os
import httpx

client = httpx.Client(verify=False)

llm = ChatOpenAI(
    base_url="https://genailab.tcs.in",
    model="azure_ai/genailab-maas-DeepSeek-V3-0324",
    api_key="sk-INQ2XmqjeTK6C9fPzrqh4Q",
    http_client=client
)

result=llm.invoke("Hello, how are you and whats your name")
print(result)
exit