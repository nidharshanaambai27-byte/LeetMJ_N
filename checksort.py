class Solution(object):
    def check(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        count_breaks = 0
        n = len(nums)
        
        # Check for breaks in the non-decreasing order
        for i in range(n):
            if nums[i] > nums[(i + 1) % n]:
                count_breaks += 1
                # If there's more than one break, it's not a valid sorted and rotated array
                if count_breaks > 1:
                    return False
        
        # Valid if there's at most one break
        return True