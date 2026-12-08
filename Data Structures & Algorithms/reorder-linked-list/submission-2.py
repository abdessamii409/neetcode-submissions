# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head.next: return
        one_step , two_steps = head , head
        while two_steps and two_steps.next:
            one_step=one_step.next
            two_steps=two_steps.next.next
        
        second = one_step.next
        one_step.next = None
        current = second
        prev = None
        while current:
            next_node=current.next
            current.next=prev
            prev=current
            current = next_node
        
        first = head
        second = prev
        while second:
            f_next, s_next = first.next, second.next
            first.next, second.next = second, f_next
            first, second = f_next, s_next
        
        