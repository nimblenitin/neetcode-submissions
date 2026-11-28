class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        top, bottum = 0, len(matrix)
        left, right = 0, len(matrix[0])

        while left < right and top < bottum:
            for i in range(left, right):
                res.append(matrix[top][i])
            top += 1

            for j in range(top, bottum):
                res.append(matrix[j][right - 1])
            right -= 1

            if not left < right or not top < bottum:
                break
            
            for k in range(right - 1, left - 1, -1):
                res.append(matrix[bottum - 1][k])
            bottum -= 1
        
            for m in range(bottum - 1, top - 1, -1):
                res.append(matrix[m][left])
            left += 1
        return res
            
