def sortByFrequency(arr):
    freq={}
    for num in arr:
        if num in freq:
            freq[num]+=1
        else:
            freq[num]=1
    arr.sort(key=lambda x:freq[x],reverse=True)
    return arr
arr = [4, 5, 6, 5, 4, 3, 5]
print(sortByFrequency(arr))