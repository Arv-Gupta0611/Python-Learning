# Exp 7: Word frequency -> top 10 words written to a new file
# Needs a file named input.txt in the same folder

file = open("input.txt", "r")
text = file.read().lower()
file.close()

# remove punctuation
for ch in ".,!?;:\"'()-":
    text = text.replace(ch, "")

words = text.split()

# count words
count = {}
for w in words:
    if w in count:
        count[w] = count[w] + 1
    else:
        count[w] = 1

# pick the top 10 (find max, remove it, repeat)
out = open("top10.txt", "w")
for i in range(10):
    if len(count) == 0:
        break
    best = ""
    best_count = 0
    for w in count:
        if count[w] > best_count:
            best = w
            best_count = count[w]
    line = best + " : " + str(best_count)
    print(line)
    out.write(line + "\n")
    del count[best]
out.close()

print("\nTop 10 words saved in top10.txt")
