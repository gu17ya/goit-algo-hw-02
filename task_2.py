from collections import deque

def is_palindrome(text: str) -> bool:
    """
    Перевіряє, чи є рядок паліндромом
    (ігнорує регістр та пробіли)
    """
    # приводимо рядок до нижнього регістру та прибираємо пробіли
    filtered = "".join(ch.lower() for ch in text if ch.isalnum())
    d = deque(filtered)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True

def main():
    user_input = input("Введіть рядок для перевірки: ")
    if is_palindrome(user_input):
        print("✅ Це паліндром")
    else:
        print("❌ Це не паліндром")

if name == "main":
    main()