# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or head.next is None: return head
        node = head.next
        head.next = None #point to previous
        while True:
            next_node = node.next
            node.next = head #point to previous
            if next_node is None:
                return node
            head = node
            node = next_node