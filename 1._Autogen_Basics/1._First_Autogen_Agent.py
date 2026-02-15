#!/usr/bin/env python
# coding: utf-8

# # Our First Autogen Agent

# In[3]:


print("Hello World")


# # My First AutoGen Agent (v0.4)
# In this notebook, we’ll build a simple agent using AutoGen v0.4 and OpenAI’s GPT-4. We’ll ask it a fun question and see how it responds. This is the latest version, so you’re learning the cutting-edge way to create AI agents!

# In[6]:


from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')


# ## Connecting to the Model
# We use `OpenAIChatCompletionClient` to link our agent to GPT-4. In v0.4, this replaces the older `llm_config` approach.

# In[7]:


model_client = OpenAIChatCompletionClient(model='gpt-4',api_key=api_key)


# ## Building the Agent
# The `AssistantAgent` is a conversational AI that can respond to tasks. We’ll give it a name and connect it to our model.

# In[10]:


assistant = AssistantAgent(name = 'my_assistant',model_client=model_client)


# ## Asking the Agent a Question
# We’ll use the `run` method—a simple way in v0.4 to get a response. Watch this!

# In[ ]:


result = await assistant.run(task = "Tell me a fun fact about space.")

print(result)


# In[13]:


print(result.messages[-1].content)


# In[14]:


result = await assistant.run(task = "Tell me what is 5+25")
print(result.messages[-1].content)

