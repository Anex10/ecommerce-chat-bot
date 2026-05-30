from langchain.chat_models import ChatOpenAI
from app.config import OPENROUTER_API_KEY
from langchain.prompts import PromptTemplate
import json
import os

llm= ChatOpenAI(
    model="gpt_3.5-turbo",
    temperature=0,
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https.//openrouter.ai/api/v1"
    )

prompt=PromptTemplate(
    input_variables=["query"],
    template="""
    You are intent detection engine for an ecommerce clothing chatbot.
    
    
    Extract:
    - intent (one of: BROWSE_PRODUCTS,ADD_TO_CART,VIEW_CART,CHECKOUT,SMALL_TALK)
    - filters (gender,category,,max_price,material,color,size)

    User query: "{query}"

    Return ONLY valid JSON.
"""
)

def parse_intent(query:str):
    response=llm(prompt.format(query=query))
    return json.loads(response.content)