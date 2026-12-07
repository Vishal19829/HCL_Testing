import re
text = input()
pattern = r'\+?\d{1,3}[-.\s]?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}'
numbers = re.findall(pattern, text)
print(numbers)