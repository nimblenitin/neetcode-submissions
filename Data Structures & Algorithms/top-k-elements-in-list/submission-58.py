class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        freqL = [[]for _ in range(len(nums) + 1)]
        for ke, v in freq.items():
            freqL[v].append(ke)

        res = []
        for i in range(len(freqL) - 1, -1, -1):
            for val in freqL[i]:
                res.append(val)
                if len(res) == k:
                    return res
