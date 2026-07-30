def palindrome(text):
    text = text.lower()

    text = text.replace(" ", "")
    if text == text[::-1]:
        return True
    else:
        return False

print("racecar",palindrome)
print("hello",palindrome)
print("madam",palindrome)
print("A man a plan a canal panama",palindrome)
palindrome("racecar")




