def validate_batch(size):
    if not 1 <= size <= 100:
        raise ValueError("unsupported batch size")

def validate_note(note):
    if len(note) > 200:
        raise ValueError("note is too long")
