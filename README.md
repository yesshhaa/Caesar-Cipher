# Caesar Cipher Cracker

A Python tool that breaks Caesar cipher encryption using **frequency
analysis** — a classical cryptanalysis technique. No brute force, no
knowledge of the key required.

## How it works

The Caesar cipher shifts every letter in a message by a fixed number of
positions in the alphabet (e.g. `A → D` with a shift of 3). It's one of
the oldest known encryption methods, but it's also trivially breakable
because natural language has predictable letter frequencies.

In English text, **'E' is statistically the most common letter**. So if
you count letter frequencies in an encrypted message, the most frequent
letter is very likely the encrypted form of 'E'. The distance between
that letter and 'E' in the alphabet reveals the shift key — and once you
have the key, you can decrypt the entire message.

This project:
1. Runs frequency analysis across a corpus of 100 sample paragraphs to
   validate that 'E' really is the dominant letter in natural English text.
2. Encrypts a test message with a random shift key, then cracks it purely
   from its letter frequency distribution — recovering both the key and
   the original plaintext.

## Usage

```bash
python caesar_cipher.py
```

This will:
- Print the most common letter in each of the 100 sample paragraphs
- Report how often 'E' was the top letter (validating the assumption
  frequency analysis relies on)
- Encrypt a sample sentence with a hidden shift key
- Crack the ciphertext and print the recovered key and decrypted message

## Example output

```
The most frequent letter in the text: L
The possible key value: 7

Attempted decryption:
The quick brown fox jumps over the lazy dog. This sentence contains
every letter of the alphabet, which makes it a great test case for
frequency analysis.
```

## Key functions

| Function | Purpose |
|---|---|
| `frequency_analysis(text)` | Counts occurrences of each letter A-Z in a text |
| `guess_shift_key(text)` | Infers the Caesar shift key by comparing the most frequent letter to 'E' |
| `decrypt(text, key)` / `encrypt(text, key)` | Shifts letters to encrypt/decrypt using a known key |
| `caesar_crack(text)` | Full pipeline: analyze, guess key, decrypt |
| `analyze_paragraphs(file_path, n)` | Batch frequency analysis across a corpus, useful for validating cryptanalysis assumptions at scale |

## Why this matters for security

Frequency analysis is a foundational cryptanalysis concept — it's the
same underlying idea behind breaking substitution ciphers historically
(including some real-world uses, like early Enigma cryptanalysis relied
on related statistical weaknesses). Understanding *why* the Caesar
cipher fails helps build intuition for what makes modern encryption
(AES, RSA) resistant to these kinds of statistical attacks: uniform
ciphertext distribution and lack of any predictable structure.

## Files

- `caesar_cipher.py` — main script
- `100_ENGLISH_TEXT.txt` — sample corpus (100 English paragraphs) used to
  validate the frequency analysis assumption
