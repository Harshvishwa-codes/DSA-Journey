# 14
# hashing/character_frequency
# character frequency count using dictionary

s = "harshh"
freq = {}

for char in s:
    if char in freq:
        freq[char] = freq[char] + 1
    else :
        freq[char] = 1

print(freq)
