from fastapi import FastAPI

from .internal import admin
from .routers import authors, books, branches, categories, loans, members

# No authentication: no token dependencies attached anywhere.
app = FastAPI()

app.include_router(books.router)
app.include_router(authors.router)
app.include_router(members.router)
app.include_router(loans.router)
app.include_router(categories.router)
app.include_router(branches.router)
app.include_router(
    admin.router,
    prefix="/admin",
    tags=["admin"],
    responses={418: {"description": "I'm a teapot"}},
)


@app.get("/")
async def root():
    return {"message": "Library Management System"}
