def greet(name):
    if not name or not name.strip():
        return "Hello, Guest! Welcome to Git Practical 3."
    return f"Hello, {name.strip^(^)}! Welcome to Git Practical 3."

if __name__ == "__main__":
    user_name = input("Enter your name: ")
    print(greet(user_name))
