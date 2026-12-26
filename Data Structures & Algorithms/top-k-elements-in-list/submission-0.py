class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums)+ 1)] # making len(nums) + 1 empty lists
        
        for n in nums:
            count[n] = 1 + count.get(n, 0) # count.get(n, 0) either get the count of n or give 0
        
        for n, c in count.items():
            freq[c].append(n) # filling up in n index with count
             
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
        

             