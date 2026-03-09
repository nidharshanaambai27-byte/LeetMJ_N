class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        words = s.split()
    
        # Reverse the list of words
        words.reverse()
        
        # Join with a single space
        return ' '.join(words)
        