class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        n1S, n2S = set(nums1), set(nums2)
        r1, r2 = [], []

        for v1 in n1S:
            if v1 not in n2S:
                r1.append(v1)
        
        for v2 in n2S:
            if v2 not in n1S:
                r2.append(v2)
        
        return [r1, r2]