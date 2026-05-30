from fastapi import FastAPI
from pydantic import BaseModel
from app.chatbot import create_chatbot
from app.intent_parser import parse_intent
from app.product_service import filter_products

app=FastAPI()
chatbot=create_chatbot()

class ChatRequest(BaseModel):
    message:str

@app.post("/chat")
def chat(req:ChatRequest):
   parsed = parse_intent(req.message)

   intent=parsed["intent"]
   filters=parsed.get("filters",{})

   if intent == "BROWSE_PRODUCTS":
       products = filter_products(filters)

       return {
           "reply" : f"Found {len(products)} products for you",
           "products":products
       }
   
   if intent == "VIEW_CART":
       return{"reply":"Your cart is empty","products":[]}
   
   if intent == "SMALL_TALK":
       return {"reply":"Hey👋 How can I help you shop today?"}
   
   return {"reply":"I didnt understand that yet","products":[]}