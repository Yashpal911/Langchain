from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model='deepseek-r1:1.5b')


print("Hello, What are you doing, If you wanted an mail, Please fill below details //n")

mail_type = input('What Should be the type of mail: ')
reciver_name = input("What Should be the Reciver's name: ")
mail_genre = input("What Should be the Genre (like Professional or what): ")
sender_name = input("What Should be the Sender's Name: ")



template = "Write a {type} mail for {recipent_name}, make it {genre}, The sender name is {sender_name}. Make it 2-3 lines only (not soo long)"

chat_prompt = ChatPromptTemplate.from_template(template)

prompt = chat_prompt.invoke(
    {
        'type': mail_type,
        'recipent_name' : reciver_name,
        'genre' : mail_genre,
        'sender_name' : sender_name
    }
)
result = llm.invoke(prompt)
print(result.content)