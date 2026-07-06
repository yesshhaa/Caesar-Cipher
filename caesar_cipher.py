"""
Caesar Cipher Cracker
=====================

A classical cryptanalysis tool that cracks Caesar cipher encryption using
frequency analysis. The Caesar cipher is a substitution cipher where each
letter is shifted by a fixed number of positions in the alphabet.

Because 'E' is statistically the most common letter in English text, the
most frequent letter in a Caesar-encrypted message is very likely the
encrypted form of 'E'. By comparing the two, we can recover the shift key
used to encrypt the message -- without ever knowing the key in advance.

Usage:
    python caesar_cipher.py
"""

import string

LETTERS = string.ascii_uppercase


def frequency_analysis(text):
    """Count how many times each letter A-Z appears in the given text."""
    text = text.upper()
    letter_frequency = {letter: 0 for letter in LETTERS}

    for letter in text:
        if letter in LETTERS:
            letter_frequency[letter] += 1

    return letter_frequency


def guess_shift_key(text):
    """
    Guess the Caesar cipher shift key based on the most frequent letter
    in the text, assuming it maps to 'E' (the most common letter in
    English).
    """
    freq = frequency_analysis(text)
    most_common_letter = max(freq, key=freq.get)
    key = (LETTERS.index(most_common_letter) - LETTERS.index('E')) % 26
    return key, most_common_letter


def decrypt(text, key):
    """Shift every letter in the text backwards by `key` positions."""
    decrypted = []
    for char in text:
        if char.upper() in LETTERS:
            is_upper = char.isupper()
            shifted_index = (LETTERS.index(char.upper()) - key) % 26
            new_char = LETTERS[shifted_index]
            decrypted.append(new_char if is_upper else new_char.lower())
        else:
            decrypted.append(char)
    return ''.join(decrypted)


def encrypt(text, key):
    """Shift every letter in the text forward by `key` positions (for testing)."""
    return decrypt(text, -key % 26)


def caesar_crack(text, show_decryption=True):
    """
    Analyze letter frequency, guess the shift key, and optionally decrypt
    the text using the guessed key.
    """
    key, most_common_letter = guess_shift_key(text)

    print(f"The most frequent letter in the text: {most_common_letter}")
    print(f"The possible key value: {key}")

    if show_decryption:
        print("\nAttempted decryption:")
        print(decrypt(text, key))

    return key


def read_paragraphs(file_path):
    """Read paragraphs from a text file, separated by blank lines."""
    with open(file_path, 'r', encoding='utf-8') as file:
        paragraphs = file.read().split('\n\n')
    return [p.strip() for p in paragraphs if p.strip()]


def analyze_paragraphs(file_path, num_paragraphs=100):
    """Run frequency analysis across the first N paragraphs of a text file."""
    paragraphs = read_paragraphs(file_path)
    if len(paragraphs) < num_paragraphs:
        print(f"The file only contains {len(paragraphs)} paragraphs "
              f"(requested {num_paragraphs}).")
        num_paragraphs = len(paragraphs)

    total_letter_frequency = {letter: 0 for letter in LETTERS}
    e_count = 0

    for i in range(num_paragraphs):
        text = paragraphs[i]
        freq = frequency_analysis(text)
        most_common_letter = max(freq, key=freq.get)
        print(f"Paragraph {i + 1}: Most common letter is '{most_common_letter}'")

        for letter in LETTERS:
            total_letter_frequency[letter] += freq[letter]

        if most_common_letter == 'E':
            e_count += 1

    print(f"\n'E' was the most frequent letter in {e_count} out of "
          f"{num_paragraphs} paragraphs.")

    print("\nTotal letter frequencies across all analyzed paragraphs:")
    for letter, count in total_letter_frequency.items():
        print(f"{letter} = {count}")

    return total_letter_frequency, e_count


def main():
    file_path = '100_ENGLISH_TEXT.txt'

    print("=" * 60)
    print("PART 1: Frequency analysis across the sample corpus")
    print("=" * 60)
    analyze_paragraphs(file_path, num_paragraphs=100)

    print("\n" + "=" * 60)
    print("PART 2: Cracking a Caesar-encrypted message")
    print("=" * 60)

    sample_plaintext = (
        "The quick brown fox jumps over the lazy dog. "
        "This sentence contains every letter of the alphabet, "
        "which makes it a great test case for frequency analysis."
    )
    secret_key = 7
    ciphertext = encrypt(sample_plaintext, secret_key)

    print(f"\nOriginal message (hidden from the cracker): key={secret_key}")
    print(f"Ciphertext: {ciphertext}\n")

    caesar_crack(ciphertext)


if __name__ == '__main__':
    main()
