from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

load_dotenv()
# os.getenv(if present:"model", if not then use default: "ollama:deepseek-r1:1.5b")
llm_model = os.getenv("model", "ollama:deepseek-r1:1.5b")

llm = init_chat_model(model=llm_model)

response = llm.invoke('hello')

print(response.content)