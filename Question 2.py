def longest_c_word(filename):
    f = open(filename, "r")
    text = f.read()
    f.close()

    words = text.split()

    longest = ""
    for w in words:
        if len(w) > 0:
            if w[0] == "c" or w[0] == "C":
                if len(w) > len(longest):
                    longest = w

    return longest