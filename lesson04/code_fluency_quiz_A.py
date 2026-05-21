def filter_like(word):
    if word.lower() == "like":
        word = ""
    else:
        word = word.upper()
    return word

# def filter_like(word):
#     if word.lower() == "like":
#         return ""
#     else:
#         return word.upper()

def main():
    x = filter_like("like")
    print(x)
    print(filter_like("fantastic"))

main()