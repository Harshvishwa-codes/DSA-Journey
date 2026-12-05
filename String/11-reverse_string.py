# 11
# reverse string using two pointers with list conversion

s = "harsh"
char_list = list(s)   # ['h','e','l','l','o']

left = 0
right = len(char_list) - 1

while left < right:
    char_list[left], char_list[right] = char_list[right], char_list[left]
    left += 1
    right -= 1

result = "".join(char_list)
print(result)