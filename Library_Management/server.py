
from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Library Management System")

# Store books in a list
books = []


# 1. Add a new book
@mcp.tool()
def add_book(book_id: str, title: str, author: str):
    """Add a new book to the library."""

    book_id = book_id.strip()
    title = title.strip()
    author = author.strip()

    if not book_id or not title or not author:
        return {"error": "All book details are required."}

    for book in books:
        if book["book_id"] == book_id:
            return {"error": "Book ID already exists."}

    new_book = {
        "book_id": book_id,
        "title": title,
        "author": author,
        "status": "Available",
        "issued_to": None
    }

    books.append(new_book)

    return {
        "message": "Book added successfully",
        "book": new_book
    }


# 2. View all books
@mcp.tool()
def view_all_books():
    """Display all books in the library."""

    if not books:
        return {"message": "No books found."}

    return books


# 3. Search books by title
@mcp.tool()
def search_book(title: str):
    """Search books using their title."""

    title = title.strip().lower()

    if not title:
        return {"error": "Please enter a book title."}

    result = []

    for book in books:
        if title in book["title"].lower():
            result.append(book)

    if not result:
        return {"message": "No matching books found."}

    return result


# 4. Issue a book to a student
@mcp.tool()
def issue_book(book_id: str, student_name: str):
    """Issue an available book to a student."""

    book_id = book_id.strip()
    student_name = student_name.strip()

    if not book_id or not student_name:
        return {"error": "Book ID and student name are required."}

    for book in books:
        if book["book_id"] == book_id:

            if book["status"] == "Issued":
                return {"error": "This book is already issued."}

            book["status"] = "Issued"
            book["issued_to"] = student_name

            return {
                "message": "Book issued successfully",
                "book": book
            }

    return {"error": "Book ID not found."}


# 5. Return a book
@mcp.tool()
def return_book(book_id: str):
    """Return an issued book to the library."""

    book_id = book_id.strip()

    if not book_id:
        return {"error": "Book ID is required."}

    for book in books:
        if book["book_id"] == book_id:

            if book["status"] == "Available":
                return {"error": "This book is already available."}

            book["status"] = "Available"
            book["issued_to"] = None

            return {
                "message": "Book returned successfully",
                "book": book
            }

    return {"error": "Book ID not found."}


# 6. Display available books
@mcp.tool()
def available_books():
    """Display only available books."""

    result = []

    for book in books:
        if book["status"] == "Available":
            result.append(book)

    if not result:
        return {"message": "No available books."}

    return result


# 7. Display issued books
@mcp.tool()
def issued_books():
    """Display only issued books."""

    result = []

    for book in books:
        if book["status"] == "Issued":
            result.append(book)

    if not result:
        return {"message": "No issued books."}

    return result


# Start MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")
