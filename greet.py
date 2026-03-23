def greet(name: str | None = None) -> str:
    """Return a greeting string for the given name."""
    if not name:
        return "Hello!"
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(greet("World"))
