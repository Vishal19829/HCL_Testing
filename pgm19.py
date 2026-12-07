def isAnagram(s1,s2):
    if len(s1)!=len(s2):
        return False
    freq={}
    for char in s1:
        if char in freq:
            freq[char]+=1
        else:
            freq[char]=1
    for char in s2:
        if char in freq:
            freq[char]-=1
        else:
            return False
    return True
s1 = "listen"
s2 = "silent"
print(isAnagram(s1, s2))