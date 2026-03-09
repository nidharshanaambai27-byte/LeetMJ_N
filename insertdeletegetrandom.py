import random

class RandomizedSet(object):

    def __init__(self):
        """
        Initialize your data structure here.
        """
        # Dictionary to store value -> index mapping
        self.val_to_index = {}
        # List to store values for random access
        self.values = []

    def insert(self, val):
        """
        Inserts a value to the set. Returns true if the set did not already contain the specified element.
        :type val: int
        :rtype: bool
        """
        # If value already exists, return False
        if val in self.val_to_index:
            return False
        
        # Add to dictionary with index being the current length of list
        self.val_to_index[val] = len(self.values)
        # Add to list
        self.values.append(val)
        return True

    def remove(self, val):
        """
        Removes a value from the set. Returns true if the set contained the specified element.
        :type val: int
        :rtype: bool
        """
        # If value doesn't exist, return False
        if val not in self.val_to_index:
            return False
        
        # Get index of element to remove
        index_to_remove = self.val_to_index[val]
        # Get the last element in the list
        last_val = self.values[-1]
        
        # Move the last element to the position of the element to remove
        self.values[index_to_remove] = last_val
        # Update the index of the moved element in the dictionary
        self.val_to_index[last_val] = index_to_remove
        
        # Remove the last element (which is now a duplicate)
        self.values.pop()
        # Remove the original value from dictionary
        del self.val_to_index[val]
        
        return True

    def getRandom(self):
        """
        Get a random element from the set.
        :rtype: int
        """
        return random.choice(self.values)

