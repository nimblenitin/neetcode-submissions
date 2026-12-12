class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        nums1S = set(nums1)
        nums2S = set(nums2)
        r1, r2 = [], []
        for n1 in nums1S:
            if n1 not in nums2S:
                r1.append(n1)
        
        for n2 in nums2S:
            if n2 not in nums1S:
                r2.append(n2)
        return [r1, r2]