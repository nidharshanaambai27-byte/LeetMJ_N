# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Create a dummy node to handle edge cases easily
        dummy = ListNode(0)
        dummy.next = head
        
        # Current node to track the node before the pair we're swapping
        current = dummy
        
        # Traverse the list and swap pairs
        while current.next and current.next.next:
            # Identify the two nodes to swap
            first = current.next
            second = current.next.next
            
            # Swap the nodes
            first.next = second.next
            second.next = first
            current.next = second
            
            # Move current pointer two steps forward
            current = current.next.next
        
        return dummy.next