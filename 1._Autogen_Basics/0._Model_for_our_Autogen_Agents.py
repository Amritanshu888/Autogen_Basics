#!/usr/bin/env python
# coding: utf-8

# # Model for Autogen Agents

# In[ ]:


from autogen_core.models import UserMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
import os
from dotenv import load_dotenv


model_client = OpenAIChatCompletionClient(
    model="gemini-1.5-flash-8b",
    api_key=''
)

response = await model_client.create([UserMessage(content="What is the capital of France?", source="user")])

print(response)
await model_client.close()


# finish_reason='stop' content='Paris\n' usage=RequestUsage(prompt_tokens=7, completion_tokens=2) cached=False logprobs=None thought=None

# In[ ]:


open_router_api_key = ''

open_router_model_client =  OpenAIChatCompletionClient(
    base_url="https://openrouter.ai/api/v1",
    model="deepseek/deepseek-r1-0528:free",
    api_key = open_router_api_key,
    model_info={
        "family":'deepseek',
        "vision" :True,
        "function_calling":True,
        "json_output": False
    }
)


response = await open_router_model_client.create([UserMessage(content="What is the capital of France?", source="user")])

print(response)
await model_client.close()


# finish_reason='stop' content='The capital of France is **Paris**.\n\nParis is not only the country\'s capital but also its largest and most populous city. Known as the "City of Light," it is a global center for art, fashion, cuisine, and culture, and home to iconic landmarks like the **Eiffel Tower**, **Notre-Dame Cathedral**, and the **Louvre Museum**.\n\nNeed more details about Paris or France? Let me know! 😊' usage=RequestUsage(prompt_tokens=13, completion_tokens=226) cached=False logprobs=None thought=None

# In[12]:


from autogen_core.models import UserMessage
from autogen_ext.models.ollama import OllamaChatCompletionClient

# Assuming your Ollama server is running locally on port 11434.
ollama_model_client = OllamaChatCompletionClient(model="llama3.2")

response = await ollama_model_client.create([UserMessage(content="What is the capital of France?", source="user")])
print(response)
await ollama_model_client.close()


# In[ ]:




