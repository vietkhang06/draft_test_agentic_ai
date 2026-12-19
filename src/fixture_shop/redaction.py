def error_summary(error):
    return type(error).__name__

def diagnostic(tags):
    return {key: tags[key] for key in ("kind", "stage") if key in tags}
