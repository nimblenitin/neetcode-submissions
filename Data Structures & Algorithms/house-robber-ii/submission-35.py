class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.maxRob(nums[1:]), self.maxRob(nums[:-1]))

    def maxRob(self, val):
        rob1 = rob2 = 0

        for n in val:
            tmp = rob2
            rob2 = max(rob2, n + rob1)
            rob1 = tmp
        return rob2
