class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        
        # Edge cases
        if not s:  # Empty string is always a subsequence
            return True
        
        s_pointer = 0
        t_pointer = 0
        
        while t_pointer < len(t):
            # If characters match, move s pointer
            if s[s_pointer] == t[t_pointer]:
                s_pointer += 1
                # If we've matched all characters in s, we're done
                if s_pointer == len(s):
                    return True
            # Always move t pointer
            t_pointer += 1
        
        return False
            