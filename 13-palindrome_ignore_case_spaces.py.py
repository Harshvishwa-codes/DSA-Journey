# 13
# strings/palindrome_ignore_case_spaces.py

s = "A man a plan a canal Panama"
cleaned = s.replace(" ", "").lower()

left = 0
right = len(cleaned) - 1

palindrome = True

while left < right:
    if cleaned[left] != cleaned[right]:
        palindrome = False
        break
    left += 1
    right -= 1

print(palindrome)
