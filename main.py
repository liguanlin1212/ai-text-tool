def clean_text(text: str) -> str:
    """
    Simple text cleaning utility:
    - lower case
    - strip whitespace
    """
    return text.lower().strip()


if __name__ == "__main__":
    user_input = input("Enter text: ")
    print(clean_text(user_input))
