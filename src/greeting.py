def greet(name):
    name = name.strip()
    if not name:
        return "Hello, guest!"
    return f"Hello, {name}! Welcome. Nice to meet you."
