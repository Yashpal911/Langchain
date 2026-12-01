from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableSequence
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model='deepseek-r1:1.5b')


print("Animal Facts")
fact_animal = input("Which Animal facts you wanted to know: ")
fact_number = input("How many facts you wanted")
fact_langugae = input("In which langugae you wanted: ")


template_1 = [
    ('system', 'You are a professional Veterinarian Doctor. You have to provide facts about animals. The Facts should be smalled to the point. Dont explain them'),
    ('human', 'Kindly Provide me {number} facts about {animal}')
]

template_2 = [
    ('system', 'You are a Professional Translator.'),
    ('human', 'Tranlate this content "{content}" into {language} langugae')
]

prompt_1 = ChatPromptTemplate.from_messages(template_1)
prompt_2 = ChatPromptTemplate.from_messages(template_2)

formatted_prompt_1 = RunnableLambda(lambda x: prompt_1.format_prompt(**x))
model_invoke = RunnableLambda(lambda x: llm.invoke(x.to_messages())) 
output_prompt_1 = RunnableLambda(lambda x: x.content)

formatted_prompt_2 = RunnableLambda(lambda x: prompt_2.format_prompt(
    content = x,
    language = fact_langugae
))

# chain = RunnableSequence(first=formatted_prompt_1, middle=[model_invoke, output_prompt_1, formatted_prompt_2, model_invoke], last= output_prompt_1)
# repsonse = chain_pipe.invoke({
#     'number': 2,
#     'animal': "Tiger",
# })


# chain_pipe_runnable = formatted_prompt_1 | model_invoke | output_prompt_1 | formatted_prompt_2 | model_invoke | output_prompt_1

chain_pipe = prompt_1 | llm | StrOutputParser() | formatted_prompt_2 | llm | StrOutputParser()


repsonse = chain_pipe.invoke({
    'number': fact_number,
    'animal': fact_animal
})

print(repsonse)