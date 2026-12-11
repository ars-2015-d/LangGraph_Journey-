from typing import TypedDict,Literal
from langgraph.graph import StateGraph,START,END
from pydantic import BaseModel

class product(BaseModel):
    name : str
    price : float
    category: Literal["food","toys","books"]

good_object= product(name="Pencil", price=10.5, category="books")
print(good_object)

bad_object = product(name="benz", price=500, category="cars")
