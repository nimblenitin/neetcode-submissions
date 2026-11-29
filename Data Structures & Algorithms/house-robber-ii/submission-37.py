class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.bestRob(nums[1:]), self.bestRob(nums[:-1]))
    def bestRob(self, nums):
        rob1 = rob2 = 0

        for n in nums:
            tmp = rob2 
            rob2 = max(rob1 + n, rob2)
            rob1 = tmp
        return rob2