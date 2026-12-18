import base64
import os
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

BASE_DIR = Path(__file__).resolve().parent
SALT_FILE = BASE_DIR / "salt.bin"
VERIFY_FILE = BASE_DIR / "master.check"
PASSWORDS_FILE = BASE_DIR / "passwords.txt"

def get_or_create_salt() -> bytes:
    if SALT_FILE.exists():
        return SALT_FILE.read_bytes()
    salt = os.urandom(16)
    SALT_FILE.write_bytes(salt)
    return salt

def derive_fernet_key(master_pwd: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=480_000,
    )
    return base64.urlsafe_b64encode(kdf.derive(master_pwd.encode("utf-8")))

def init_fernet() -> Fernet:
    salt = get_or_create_salt()
    while True:
        master_pwd = input("What is the master password? ")
        fer = Fernet(derive_fernet_key(master_pwd, salt))

        if not VERIFY_FILE.exists():
            VERIFY_FILE.write_bytes(fer.encrypt(b"MASTER_OK"))
            return fer

        try:
            if fer.decrypt(VERIFY_FILE.read_bytes()) == b"MASTER_OK":
                return fer
        except InvalidToken:
            pass

        print("Incorrect master password. Try again.")

def view(fer: Fernet) -> None:
    if not PASSWORDS_FILE.exists():
        print("No saved passwords yet.")
        return

    with PASSWORDS_FILE.open("r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            clean = line.strip()
            if not clean:
                continue
            if "|" not in clean:
                print(f"Skipping malformed line {line_num}.")
                continue

            user, enc_passw = clean.split("|", 1)
            try:
                decrypted = fer.decrypt(enc_passw.encode("ascii")).decode("utf-8")
                print(f"User: {user} | Password: {decrypted}")
            except InvalidToken:
                print(f"User: {user} | Password: [Failed to decrypt]")

def add(fer: Fernet) -> None:
    name = input("Account Name : ").strip()
    pwd = input("Password : ")
    if not name:
        print("Account name cannot be empty.")
        return

    token = fer.encrypt(pwd.encode("utf-8")).decode("ascii")
    with PASSWORDS_FILE.open("a", encoding="utf-8") as f:
        f.write(f"{name}|{token}\n")
    print("Saved.")

def main() -> None:
    fer = init_fernet()
    while True:
        mode = input(
            "Would you like to add a new password or view existing ones (view, add), press q to quit? "
        ).strip().lower()

        if mode == "q":
            break
        elif mode == "view":
            view(fer)
        elif mode == "add":
            add(fer)
        else:
            print("Invalid mode")


if __name__ == "__main__":
    main()