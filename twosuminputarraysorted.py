class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        
        left = 0
        right = len(numbers) - 1
        
        while left < right:
            current_sum = numbers[left] + numbers[right]
            
            if current_sum == target:
                # Return 1-indexed positions
                return [left + 1, right + 1]
            elif current_sum < target:
                # Sum is too small, need larger numbers
                left += 1
            else:
                # Sum is too large, need smaller numbers
                right -= 1
        
        # No solution found (shouldn't happen given problem guarantees)
        return [-1, -1]