sentence = "Python programming is very interesting"

words = sentence.split()

longest = ""

for word in words:
    count = 0

    for char in word:
        count += 1

    if count > len(longest):
        longest = word

print("Longest word:", longest)