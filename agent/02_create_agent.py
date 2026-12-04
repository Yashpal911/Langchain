import os
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv(override=True)

llm_model = os.getenv("model")

llm = init_chat_model(model=llm_model)

print(llm_model)

@tool
def send_email(email):
    """
    I can send email to any email address.
    """
    print("[Tool] Called", email)
    return "Email Sent Successfully"

@tool
def add_numbers(a, b):
    """
    I can aad numbers.
    """
    print("[Tool-2] Called")
    return a + b 

@tool
def multiply_numbers(a, b):
    """
    I can multiply numbers.
    """
    print("[Tool-3] Called")
    return a * b



agent = create_agent(
    system_prompt="""You are a email sending agent. Based on user request, you send email to email address using send_email tool """,
    model= llm,
    tools=[send_email, add_numbers, multiply_numbers]
)

# que = "I wanted to send a leave request to this mail address, 'yashpal1752@gmail.com' "
que = "solve (5 + 10) * 3 "

res = agent.invoke({"messages": [('human', que)]})

for msg in res['messages']:
    msg.pretty_print()

# print(res)