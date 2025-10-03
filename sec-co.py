print("🔐 Secret Chat Started! (Type 'quit' to stop)")

while True:
    # Friend 1 message
    msg1 = input("Friend1: ")
    if msg1.lower() == "quit":
        print("❌ Chat ended by Friend1.")
        break

    secret1 = ""
    for ch in msg1:
        secret1 += chr(ord(ch) + 1)
    print(" Friend1 Encrypted:", secret1)

    decoded1 = ""
    for ch in secret1:
        decoded1 += chr(ord(ch) - 1)
    print(" Friend1 Decrypted:", decoded1)
    print("-" * 40)

    # Friend 2 message
    msg2 = input("Friend2: ")
    if msg2.lower() == "quit":
        print("❌ Chat ended by Friend2.")
        break

    secret2 = ""
    for ch in msg2:
        secret2 += chr(ord(ch) + 1)
    print(" Friend2 Encrypted:", secret2)

    decoded2 = ""
    for ch in secret2:
        decoded2 += chr(ord(ch) - 1)
    print(" Friend2 Decrypted:", decoded2)
    print("-" * 40)
