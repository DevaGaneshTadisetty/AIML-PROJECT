# Punctuation restoration stub. Replace with CT-Transformer or a punctuator model.
def punctuate(text):
    # naive punctuation (capitalize first char, add period)
    if not text:
        return text
    t = text.strip()
    if not t.endswith('.'):
        t = t + '.'
    return t.capitalize()
