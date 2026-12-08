class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for i in nums:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1
        s =  sorted(list(d.keys()),key = lambda x : -d[x])
        return s[0:k]
        
        
        