from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mistralai.chat_models import ChatMistralAI 

from langchain.messages import HumanMessage,AIMessage

#we have used both mistral and genai model on that code, you can use any one of them by commenting the other one. I have used both to show you the difference in response and also to show you how to use both of them in the same code. You can use any one of them as per your requirement.

model_1 = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
model = ChatMistralAI(model="mistral-small-latest")


messages = []

while True:
  user_input = input("Enter Prompt: ")
  messages.append(HumanMessage(content=user_input)) #userinput ko append kare ge humanmessage ke form me
  response = model.invoke(messages)
  messages.append(AIMessage(content=response.content)) # yaha response ko append kare ge Aimessage ke form me
  print(response.text)
