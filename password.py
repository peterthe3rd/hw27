import random
import string

def generate_password(length=5):
    pool = string.ascii_letters + string.digits
    return ''.join(random.choice(pool) for _ in range(length))

if __name__ == "__main__":
    try:
        n = int(input("Password length (default 5): ") or 5)
    except Exception:
        n = 5
    print(generate_password(n))
