# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next: return
        nodes=[]
        while head:
            nodes.append(head)
            head=head.next
        
        
        for i in range(len(nodes)//2):
            head=nodes[i]
            head.next=nodes[len(nodes)-i-1]
            if i+1 == len(nodes)//2 and len(nodes)%2==0:
                nodes[i+1].next=None
                return
            nodes[len(nodes)-i-1].next=nodes[i+1]
        nodes[len(nodes)-(len(nodes)//2)-1].next=None
        
        