"""Initial version with OOPS"""
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class BookRequest(BaseModel):
  id: Optional[int] = Field(description="ID is not needed on create", default=None)
  title: str = Field(min_length=3, max_length=10)
  author: str = Field(min_length=1)
  description: str = Field(min_length=4, max_length=100)
  rating: int = Field(gt=1, lt=200)

  model_config = {
    "json_schema_extra": {
      "example":{
        "title": "A new book", 
        "author": "Coding With Antony",
        "description": "nice book",
        "rating": 5
      }
    }
  }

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

#Adding automatic incremental id

def add_book_id(book: Books):
  if len(books)>0:
    book.id = books[-1].id + 1
    return 
  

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


@app.post("/books/create-book")
async def create_books(book_request: BookRequest):
  book = Books(**book_request.model_dump())
  books.append(add_book_id(book))

@app.get("/books/read/{book_id}")
async def read_book(book_id: int):
  for i in books:
    if i.id == book_id:
      return i

@app.get("/books/rating/{rating}")
async def read_boob_by_rating(rating: int):
  ls = set()
  for i in books:
    if i.rating == rating:
      ls.add(i)

  return ls
