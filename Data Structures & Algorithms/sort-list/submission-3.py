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
        t = sorted(nodes.items(), key=lambda item: item[1])

        for i in range(len(t)-1):
            t[i][0].next = t[i+1][0]
        return t[0][0]
        
    
        
        
