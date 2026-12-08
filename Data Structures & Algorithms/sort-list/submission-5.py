# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head : return head
        node=head
        nodes={}
        while node:
            prev=node
            nodes[node]=node.val
            node = node.next
            prev.next=None
        n = sorted(nodes, key=nodes.get)
        for i in range(len(n) - 1):
            n[i].next = n[i + 1]
        return n[0]
        
    
        
        
