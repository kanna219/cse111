import random

def main():
    numbers = [16.2, 75.1, 52.3]
    print(f"numbers {numbers}")

    append_random_numbers(numbers)
    print(f"numbers {numbers}")

    append_random_numbers(numbers, 3)
    print(f"numbers {numbers}")

    words = ['join', 'love', 'smile']
    append_random_words(words, 3)
    print(f"words {words}")

def append_random_numbers(numbers_list, quantity=1):
    
    count = 1
    while count < quantity:
        random_num = random.uniform(0.0, 100.0)
        rounded_num = round(random_num, 1)
        numbers_list.append(rounded_num)
        count += 1

def append_random_words(words_list, quantity=1):
    candidates = ['cloud', 'head', 'heart', 'smile', 'love', 'sky', 'ocean']
    
    count = 1
    while count < quantity:
        random_word = random.choice(candidates)
        words_list.append(random_word)

if __name__ == "__main__":
    main()