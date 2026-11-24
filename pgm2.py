def rotate(nums, k):
    n = len(nums)
    if n == 0:
        return nums
    k = k % n
    nums.reverse()
    nums[:k] = reversed(nums[:k])
    nums[k:] = reversed(nums[k:])
    return nums
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
print(rotate(nums, k))