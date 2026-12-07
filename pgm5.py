def nextGreater(nums):
    n=len(nums)
    ans=[-1]*n
    stack=[]
    for i in range (2*n):
        while stack and arr[stack[-1]]<arr[i%n]:
            index=stack.pop()
            ans[index]=arr[i%n]
        if i<n:
            stack.append(i)
    return ans
arr=[1,2,1]
print(nextGreater(arr))