from langchain_ollama import ChatOllama 
from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model='deepseek-r1:1.5b')

movie = [
    ("system", "You are a movie critic."),
    ("human", "Tell me the summary of {movie}")
]

plot = [
    ("system", "You are a movie critic."),
    ("human", "Analyze the plot, {plot} , What are its strengths and weaknesses")
 ]

characters =[
    ("system", "You are a movie critic."),
    ("human", "Analyze the characters mentioned in this movie summary: {plot}. What are their strengths and weaknesses?")
]

movie_prompt = ChatPromptTemplate.from_messages(movie)
plot_prompt = ChatPromptTemplate.from_messages(plot)
char_prompt = ChatPromptTemplate.from_messages(characters)

plot_formatted = RunnableLambda(lambda x: plot_prompt.format_prompt(plot=x)) 
char_formatted = RunnableLambda(lambda x: char_prompt.format_prompt(plot=x)) 



plot_chain = plot_formatted | llm | StrOutputParser()
char_chain = char_formatted | llm | StrOutputParser()


chain = ( movie_prompt | llm | StrOutputParser() | RunnableParallel(plot = plot_chain, char_prompt = char_chain))  

# chain = ( movie_prompt | llm | StrOutputParser() | RunnableLambda(lambda x: {"plot": x}) | RunnableParallel(plot = plot_formatted, char_prompt = char_formatted)) | llm

response = chain.invoke({
    'movie': 'Inception' 
})

for key, value in response.items():
    print(f"\n{'=' * 50}")
    print(key.upper())
    print('=' * 50)
    print(value)