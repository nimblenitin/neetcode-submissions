class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        freqL = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        for val, fre in freq.items():
            freqL[fre].append(val)
        
        res = []
        for i in range(len(freqL) - 1, -1, -1):
            for valu in freqL[i]:
                res.append(valu)
                if len(res) == k:
                    return res