class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        left = 0
        right = len(matrix) - 1
        mid = 0

        while left <= right:
            mid = (left + right) // 2
            current = matrix[mid]
            
            if target < current[0]:
                right = mid - 1
            elif target > current[-1]:
                left = mid + 1
            else:
                left = mid
                break
            
        
        outer_arr = left
        print(outer_arr)
        if outer_arr > len(matrix) - 1:
            return False
        if len(matrix[outer_arr]) == 1:
            return matrix[outer_arr][0] == target

        left = 0
        right = len(matrix[outer_arr]) - 1

        while left <= right:
            mid = (left + right) // 2
            current = matrix[outer_arr][mid] 
            if current == target:
                return True
            elif current < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return False
            

        
