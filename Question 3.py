def is_valid_url(url):
    if url.startswith("http://"):
        rest = url[7:]
    elif url.startswith("https://"):
        rest = url[8:]
    else:
        return False

    if len(rest) == 0:
        return False

    if rest.find(" ") != -1:
        return False

    dot_position = rest.find(".")
    if dot_position == -1:
        return False

    if dot_position == 0:
        return False

    after_dot = rest[dot_position + 1:]
    if len(after_dot) == 0:
        return False

    return True