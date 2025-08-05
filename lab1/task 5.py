def word_frequencies(text):
    words = text.split()
    freq = {}
    for word in words:
        word = word.lower().strip('.,!?;:"\'()[]{}')
        if word:
            freq[word] = freq.get(word, 0) + 1
    return freq

if __name__ == "__main__":
    input_text = input("Enter a string: ")
    frequencies = word_frequencies(input_text)
    for word, count in frequencies.items():
        print(f"{word}: {count}")