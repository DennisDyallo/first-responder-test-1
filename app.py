from fastapi import FastAPI

from greet import greet

app = FastAPI()


@app.get("/greet/{name}")
def greet_endpoint(name: str) -> dict[str, str]:
    return {"greeting": greet(name)}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}