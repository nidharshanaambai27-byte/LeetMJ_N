class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        """
        
        # Define the mapping of values to Roman symbols, including subtractive forms
        values = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]
        
        result = ""
        
        # Process from largest to smallest value
        for value, symbol in values:
            # While we can subtract this value, add its symbol
            while num >= value:
                result += symbol
                num -= value
        
        return result
            