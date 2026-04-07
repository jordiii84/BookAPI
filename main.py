"""
FastAPI Exercise Project
Implement the 3 endpoints described in README.md
"""

from fastapi import FastAPI

app = FastAPI(
    title="Book API",
    description="A simple book management API",
    version="1.0.0"
)

# TODO: Implement the endpoints here


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
