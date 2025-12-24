import string

ALPHABET = string.ascii_uppercase
ALPHA_LEN = 26

EMOJI_TABLE = [
    "😀","😃","😄","😁","😆","😅","😂","🤣","😊","😇",
    "🙂","🙃","😉","😌","😍","🥰","😘","😗","😙","😚",
    "😋","😛","😝","😜","🤪","🤨"
]

EMOJI_TO_CHAR = {EMOJI_TABLE[i]: ALPHABET[i] for i in range(26)}

def vigenere_encrypt(plaintext, key):
    plaintext = plaintext.upper()
    key = key.upper()
    result = ""
    key_index = 0

    for char in plaintext:
        if char in ALPHABET:
            p = ALPHABET.index(char)
            k = ALPHABET.index(key[key_index % len(key)])
            c = (p + k) % ALPHA_LEN
            result += ALPHABET[c]
            key_index += 1
        else:
            result += char   # preserve spaces & symbols

    return result

def vigenere_decrypt(ciphertext, key):
    ciphertext = ciphertext.upper()
    key = key.upper()
    result = ""
    key_index = 0

    for char in ciphertext:
        if char in ALPHABET:
            c = ALPHABET.index(char)
            k = ALPHABET.index(key[key_index % len(key)])
            p = (c - k) % ALPHA_LEN
            result += ALPHABET[p]
            key_index += 1
        else:
            result += char

    return result

def text_to_emoji(text):
    out = ""
    for c in text:
        if c in ALPHABET:
            out += EMOJI_TABLE[ALPHABET.index(c)]
        else:
            out += c
    return out

def emoji_to_text(emoji_text):
    out = ""
    for e in emoji_text:
        if e in EMOJI_TO_CHAR:
            out += EMOJI_TO_CHAR[e]
        else:
            out += e
    return out

def encrypt_message(message, key):
    cipher = vigenere_encrypt(message, key)
    return text_to_emoji(cipher)

def decrypt_message(emoji_cipher, key):
    text = emoji_to_text(emoji_cipher)
    return vigenere_decrypt(text, key)

