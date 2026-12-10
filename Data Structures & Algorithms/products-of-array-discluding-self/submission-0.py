class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        preffix = [0]*n
        suffix = [0]*n
        res = [0]*n
        s = p = 1
        for i in range(n):
            p *= nums[i]
            preffix[i] = p
        for i in range(n-1 , -1 , -1):
            s *= nums[i]
            suffix[i] = s
        for i in range(n):
            right = preffix[i-1] if i>0 else 1 
            left = suffix[i+1] if i < n-1 else 1
            res[i] = right*left
        return res
    