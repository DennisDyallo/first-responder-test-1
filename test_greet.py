from greet import greet

def test_greet_returns_string():
    result = greet("Alice")
    assert result == "Hello, Alice!"

def test_greet_world():
    result = greet("World")
    assert result == "Hello, World!"

def test_greet_none():
    result = greet(None)
    assert result == "Hello!"

def test_greet_empty():
    result = greet("")
    assert result == "Hello!"
