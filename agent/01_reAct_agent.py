from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

load_dotenv()

llm_model = os.getenv("model")

llm = init_chat_model(model=llm_model)

response = llm.invoke('hello')

print(response.content)