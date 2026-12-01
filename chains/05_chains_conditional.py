from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model='deepseek-r1:1.5b')


review = 'Worst service ever! I wasted my money and time. I would never recommend this to anyone.'
# review = 'Not satisfied with the overall experience. Some things were good, but many areas need improvement.'
# review = 'Good quality and helpful staff. The experience was positive overall'
# review = 'Absolutely amazing experience! The service was outstanding, the staff was very helpful, and everything exceeded my expectations'

input_tempalte = [
    ('system', 'You are a Human Helping Bot. Only Provide One word answer, use only keyword , keywords are : Good, Poor.'),
    ('human', 'Read this full review and find out what we can say that it belongs to which keyword, review = \"{feedback}\"')
]

input_formatted = ChatPromptTemplate.from_messages(input_tempalte)

good_feedback =[
    ('system', 'You are a Human Helping Bot.'),
    ('human', 'Write a Thankful short message to the client. based on thier review = \"{feedback}\"')
]

good_formatted = ChatPromptTemplate.from_messages(good_feedback)

bad_feedback =[
    ('system', 'You are a Human Helping Bot.'),
    ('human', 'Write a Appology short message to the client. based on thier review = \"{feedback}\"')
]

bad_formatted = ChatPromptTemplate.from_messages(bad_feedback)

branches = RunnableBranch(
    (
        lambda x: "Good" in x,
        good_formatted | llm | StrOutputParser() 
    ),
    (
        lambda x: "Poor" in x,
        good_formatted | llm | StrOutputParser() 
    ),
    good_formatted | llm | StrOutputParser()
)

chain = (input_formatted | llm | StrOutputParser() | branches )

response = chain.invoke({
    "feedback" : review
})

print(response)