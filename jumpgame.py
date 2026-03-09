class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        goal=nums[len(nums) - 1]

        for i in range(len(nums)-2,-1,-1):
            if i+nums[i] >= goal:
                goal = i
        if goal == 0:
            return True

        return False       
    
s = Solution()
print(s.canJump([2,3,1,1,4]))