from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableSequence

llm = ChatOllama(model='deepseek-r1:1.5b')

print("Wanted to listen a Joke \n")
genre =  input("Which Genre of Joke wanted: ")
number = input("How many Jokes you wanted: ")

template = [
    ("system", "You are a comedian who tells jokes about {jokes}. But only tell short jokes, Maximum 3 lines per joke" ),
    ("human", "Tell me {number} of Jokes")
]


prompt = ChatPromptTemplate.from_messages(template)

formatted_prompt = RunnableLambda(lambda x: prompt.format_prompt(**x))
invoke_model = RunnableLambda(lambda x: llm.invoke(x.to_messages()))
parse_output = RunnableLambda(lambda x: x.content)

# chain = RunnableSequence(first=formatted_prompt, middle=[invoke_model], last=parse_output)
chain = formatted_prompt | invoke_model | parse_output

result = chain.invoke({
    'jokes' : genre,
    'number' : number
})

print(result)