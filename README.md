# Library Management System using MCP

## Overview
A Python-based Library Management System integrated with Claude Desktop using Model Context Protocol (MCP).

Users can manage library operations through natural language commands in Claude Desktop.

## Features
- Add new books with ID, title, and author.
- View all books.
- Search books by title.
- Issue books to students.
- Return issued books.
- Display available books.
- Display issued books.
- Prevent duplicate book IDs and invalid operations.

## Technologies Used
- Python
- Model Context Protocol (MCP)
- Claude Desktop

## Project Structure
- `server.py` – MCP server containing all library management tools.
- `requirements.txt` – Required Python dependency.
- `README.md` – Project documentation.

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
python server.py
```

Configure the server in Claude Desktop to interact with the library tools.

## Note
Book information is currently stored in an in-memory Python list. Data resets when the server restarts.

## Author
Nithish G S
