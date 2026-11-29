text = "X-DSPAM-Confidence:    0.8475"

pos = text.find(':')
position = text[pos + 1:]
val = float(position.strip())

print(val)

#How it works step by step (and why this is gold for AI)

#1. `text.find(':'):` Finds the exact position where the colon (:) is located.

#2. `text[pos + 1:]` (Slicing): Cuts the text starting one character after the colon (`pos + 1`) to the end of the string (by leaving empty space after the colon in `[pos + 1:]`, Python takes everything that remains).

#3. `.strip()` + `float()`: `.strip()` removes any extra whitespace before the number, and `float()` converts the text "0.8475" into a real decimal number (0.8475). (Note: even `float(text[pos + 1:])` works directly because `float()` ignores spaces, but using `.strip()` is excellent data cleaning practice.)