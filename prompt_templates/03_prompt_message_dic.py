from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv

llm_model = os.getenv("model")

llm = init_chat_model(model=llm_model)

print("Wanted to listen a Joke \n")
genre =  input("Which Genre of Joke wanted: ")
number = input("How many Jokes you wanted: ")

template = [
    {"role":"system", "content": "You are a comedian who tells jokes about {jokes}. But only tell short jokes, Maximum 3 lines per joke" },
    {"role": "human", "content": "Tell me {number} of Jokes"}
]

prompt = ChatPromptTemplate.from_messages(template)

chat_prompt = prompt.invoke({
    'jokes' : genre,
    'number' : number
})

response = llm.invoke(chat_prompt).content

print(response)