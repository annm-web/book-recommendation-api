from fastapi import FastAPI

app = FastAPI()

# our "database" for now - just a list
books = [
    {"id": 1, "title": "Atomic Habits", "author": "James Clear", "genre": "self-help", "read": False},
    {"id": 2, "title": "Deep Work", "author": "Cal Newport", "genre": "self-help", "read": False},
    {"id": 3, "title": "Harry Potter", "author": "J.K. Rowling", "genre": "fiction", "read": False},
    {"id": 4, "title": "The Alchemist", "author": "Paulo Coelho", "genre": "fiction", "read": True},
]

# 1. Get all books
@app.get("/books")
def get_all_books():
    return books


# 2. Get books by genre
@app.get("/books/genre/{genre}")
def get_by_genre(genre: str):
    filtered = [book for book in books if book["genre"] == genre]
    if not filtered:
        return {"message": f"no books found for genre: {genre}"}
    return filtered


# 6. Recommend unread books based on genre of books already read
@app.get("/books/recommend/{user_id}")
def recommend_books(user_id: int):
    # find genres the user has already read
    read_genres = [book["genre"] for book in books if book["read"] == True]

    if not read_genres:
        return {"message": "no reading history found, read some books first"}

    # recommend unread books in the same genres
    recommendations = [
        book for book in books
        if book["genre"] in read_genres and book["read"] == False
    ]

    if not recommendations:
        return {"message": "no new recommendations, you have read everything!"}

    return {
        "user_id": user_id,
        "based_on_genres": list(set(read_genres)),
        "recommendations": recommendations
    }


# 3. Add a new book
@app.post("/books")
def add_book(book: dict):
    new_id = len(books) + 1
    book["id"] = new_id
    book["read"] = False
    books.append(book)
    return {"message": "book added successfully", "book": book}

# 4. Mark a book as read
@app.put("/books/{book_id}/read")
def mark_as_read(book_id: int):
    for book in books:
        if book["id"] == book_id:
            book["read"] = True
            return {"message": "marked as read", "book": book}
    return {"message": "book not found"}


# 5. Delete a book
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            books.pop(index)
            return {"message": "book deleted successfully"}
    return {"message": "book not found"}


@app.get("/books/search/{query}")
def search_books(query: str):
    results = [book for book in books if query.lower() in book["title"].lower()]
    if not results:
        return {"message": f"no books found for: {query}"}
    return results