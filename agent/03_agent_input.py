import os
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv(override=True)

llm_model = os.getenv("model")
llm = init_chat_model(model=llm_model)


@tool
def send_email(email: str):
    """Send an email to the provided email address."""
    print("[Tool] Called:", email)
    return "Email Sent Successfully"


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers."""
    print("[Tool-2] Called")
    return a + b


@tool
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers."""
    print("[Tool-3] Called")
    return a * b


agent = create_agent(
    system_prompt="""
    You are a multi-specialist AI assistant.

    - For email requests, draft an email and use send_email.
    - For addition, use add_numbers.
    - For multiplication, use multiply_numbers.
    - Only use tools for answer.
    """,
    model=llm,
    tools=[send_email, add_numbers, multiply_numbers]
)

# Conversation history
history = []

while True:
    query = input("\nUser: ")

    if query.lower() in ["exit", "quit", "bye"]:
        print("Agent: Goodbye!")
        break

    history.append(("human", query))

    res = agent.invoke({
        "messages": history
    })

    # Update conversation history
    history = res["messages"]

    # Print final response
    print("\nAgent:", history[-1].content)

print(history)