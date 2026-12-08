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
        nodes = sorted(nodes, key=nodes.get)
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i + 1]
        return nodes[0]
        
    
        
        
