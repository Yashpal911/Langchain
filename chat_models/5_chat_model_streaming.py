from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser 

load_dotenv()

llm_model = os.getenv('model')

llm = init_chat_model(model=llm_model, streaming=True)

res= llm.stream('Hello')

for chunks in res:
    print(chunks.content, end="", flush=True)