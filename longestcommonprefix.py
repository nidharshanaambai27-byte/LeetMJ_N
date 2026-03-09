class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
        
        # Start with the first string as the initial prefix
        prefix = strs[0]
        
        # Compare with each subsequent string
        for i in range(1, len(strs)):
            # While the current string doesn't start with the prefix
            while not strs[i].startswith(prefix):
                # Shorten the prefix by one character
                prefix = prefix[:-1]
                # If prefix becomes empty, no common prefix
                if not prefix:
                    return ""
        
        return prefix
            