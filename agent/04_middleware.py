import os
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware, PIIMiddleware
from dotenv import load_dotenv

load_dotenv(override=True)

llm_model = os.getenv("model")

llm = init_chat_model(model=llm_model)

agent = create_agent(
    system_prompt="You are a helpful agent",
    model = llm,
    middleware=[SummarizationMiddleware(
        model=llm,
        trigger=('messages', 4),
        keep=('messages', 2)
    ),
    PIIMiddleware("credit_card" , strategy = 'mask'),
    PIIMiddleware("email" , strategy = 'redact')
    ]
)

history=[]

while True:
    query = input('User: ')
    if query == 'end':
        break
    history.append(('human',query))

    res = agent.invoke({
        "messages": history
    })

    history = res['messages']

    print(history[-1].content)
    print(len(history))

for h in history:
    print(type(h).__name__, ":", h.content)