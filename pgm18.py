import unicodedata
def normalize(s):
    s=s.casefold()
    s=unicodedata.normalize('NFKD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    return ''.join(sorted(s))
def groupAnagrams(words):
    groups={}
    for word in words:
        key = normalize(word)
        if key not in groups:
            groups[key]=[]
        groups[key].append(word)
        return list(groups.values())
words = ["Listen", "Silent", "enlist", "café", "face", "Écaf", "Tea", "Eat"]
print(groupAnagrams(words)) 