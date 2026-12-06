def validate_batch(size):
    if size < 1:
        raise ValueError("unsupported batch size")

def validate_note(note):
    if len(note) > 20000:
        raise ValueError("note is too long")
