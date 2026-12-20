import argparse
import secrets
import string

def generate(length=14, symbols=True):
    alphabet = string.ascii_letters + string.digits
    if symbols:
        alphabet += "!@#$%^&*-_?"

    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if (any(c.islower() for c in password) and any(c.isupper() for c in password)
                and any(c.isdigit() for c in password)):
            return password

def strength(password):
    score = sum([len(password) >= 12, any(not c.isalnum() for c in password), len(set(password)) > 8])
    return ["weak", "okay", "good", "strong"][score]

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, default=14)
    parser.add_argument("--no-symbols", action="store_true")
    args = parser.parse_args()

    password = generate(args.length, not args.no_symbols)
    print(password, "->", strength(password))
