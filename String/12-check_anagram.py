# 12 
# check anagram using sorted comparison with flag variable
s1 = "abc"
s2 = "abcd"

if len(s1) != len(s2):
    print(False)
else:
    x1  = list(s1)
    x1.sort()
    x2 = list(s2)
    x2.sort()

    anagram = True

    for i in range(len(x1)):
        if x1[i] != x2[i]:
            anagram = False
    print(anagram)
