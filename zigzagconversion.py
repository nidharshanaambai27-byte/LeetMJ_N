class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        
        # Edge cases
        if numRows == 1 or numRows >= len(s):
            return s
        
        # Create an array of strings for each row
        rows = [''] * numRows
        current_row = 0
        going_down = False
        
        # Build each row by traversing the string
        for char in s:
            rows[current_row] += char
            
            # Change direction when we hit the top or bottom row
            if current_row == 0 or current_row == numRows - 1:
                going_down = not going_down
            
            current_row += 1 if going_down else -1
        
        # Combine all rows
        return ''.join(rows)
            