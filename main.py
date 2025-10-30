"""Initial version with OOPS"""
from fastapi import Body, FastAPI

app = FastAPI()

class Books():
  id: int
  title: str
  author: str
  description:str
  rating: int

  def __init__(self, id, title, author, description, rating):
    self.id = id
    self.title = title
    self.author = author
    self.description = description
    self.rating = rating


books = [
  Books(1, "CS", "Antony", "Nice Book for CS", 5),
  Books(2, "CC", "Alwin", "Nice Book for CC", 4),
  Books(3, "CA", "Amrutha", "Nice Book for CA", 3),
  Books(4, "ST", "Fred", "Nice Book for ST", 2),
  Books(5, "MS", "Athul", "Nice Book for MS", 4)
]

@app.get("/books/read_all")
async def read_all_books():
  """read all books using basic get operation"""
  return books