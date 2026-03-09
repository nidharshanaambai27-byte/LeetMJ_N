class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 1:
            return 0
        
        jumps = 0
        current_end = 0
        farthest = 0
        
        for i in range(n - 1):
            # Update the farthest point we can reach from current position
            farthest = max(farthest, i + nums[i])
            
            # If we've reached the end of our current jump range
            if i == current_end:
                jumps += 1
                current_end = farthest
                
                # If we can already reach the last index, break
                if current_end >= n - 1:
                    break
        
        return jumps