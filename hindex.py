class Solution(object):
    def hIndex(self, citations):
        """
        :type citations: List[int]
        :rtype: int
        """
        # Sort citations in descending order
        citations.sort(reverse=True)
        
        h = 0
        for i, citation in enumerate(citations):
            # At index i (0-based), we have i+1 papers
            # If this paper has at least i+1 citations
            if citation >= i + 1:
                h = i + 1
            else:
                break
        
        return h