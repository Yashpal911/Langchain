from langchain.tools import tool

@tool
def send_email(email):
    """ This is a send email function """
    return 'Email Send successfully'

res = send_email.invoke("yashpal1752@gmail.com")
print(res)