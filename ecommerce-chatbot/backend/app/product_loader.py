import json
from langchain.schema import Document

def load_products():
    with open("data/products.json","r") as f:
        products= json.load(f)

    docs=[]
    for p in products:
        content=f"""
        Name:{p['name']}
        Category:{p['category']}
        Gender:{p['gender']}
        Price:{p['price']}
        Material:{p['material']}
        Description:{p['description']}
    """
        docs.append(Document(page_content=content,metadata=p))

    return docs