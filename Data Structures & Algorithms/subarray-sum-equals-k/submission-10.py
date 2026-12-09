class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        tot = {0: 1}
        totS = 0
        ways = 0 
        for n in nums:
            totS += n

            if (totS - k) in tot:
                ways += tot[totS - k]
            tot[totS] = tot.get(totS, 0) + 1
        return ways