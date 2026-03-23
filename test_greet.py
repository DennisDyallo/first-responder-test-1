from greet import greet

def test_greet_returns_string():
    result = greet("Alice")
    assert result == "Hello, Alice!"

def test_greet_world():
    result = greet("World")
    assert result == "Hello, World!"
