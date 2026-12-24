class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        nums1H = {v: i for i, v in enumerate(nums1)}
        stack = []
        res = [-1] * len(nums1)
        for n in nums2:
            while stack and stack[-1] < n:
                v = stack.pop()
                res[nums1H[v]] = n
            if n in nums1:
                stack.append(n)
        return res