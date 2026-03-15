class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Handle empty input
        if not digits:
            return []
        
        # Mapping of digits to letters (like on telephone buttons)
        phone_map = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }
        
        result = []
        
        def backtrack(combination, next_digits):
            # If no more digits to process, we have a complete combination
            if not next_digits:
                result.append(combination)
                return
            
            # Get the letters for the current digit
            current_digit = next_digits[0]
            letters = phone_map[current_digit]
            
            # For each letter, continue building the combination
            for letter in letters:
                backtrack(combination + letter, next_digits[1:])
        
        # Start backtracking with empty combination and all digits
        backtrack("", digits)
        
        return result