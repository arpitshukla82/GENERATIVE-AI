from langchain_google_genai import ChatGoogleGenerativeAI #ChatGoogleGenerativeAI initializes the Gemini model.
from dotenv import load_dotenv #load_dotenv() loads your API key

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

result = llm.invoke( #- invoke() sends a prompt to the model.
    "Write a poem about the moon in the style of Shakespeare."
)

print(result.content)#- .content accesses the response content.

#LLMS TAKE STRING INPUTS AND RETURN STRING OUTPUTS.

