from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model='deepseek-r1:1.5b')

print("Wanted to listen a Joke \n")
genre =  input("Which Genre of Joke wanted: ")
number = input("How many Jokes you wanted: ")

template = [
    ("system", "You are a comedian who tells jokes about {jokes}. But only tell short jokes, Maximum 3 lines per joke" ),
    ("human", "Tell me {number} of Jokes")
]

prompt = ChatPromptTemplate.from_messages(template)

chat_prompt = prompt.invoke({
    'jokes' : genre,
    'number' : number
})

response = llm.invoke(chat_prompt).content

print(response)