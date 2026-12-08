# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        
        m=head.val
        nodes=[]
        while head:
            nodes.append(head)
            head=head.next
        for i in range(len(nodes)//2):
            if nodes[i].val+nodes[len(nodes)-i-1].val>m:
                m=nodes[i].val+nodes[len(nodes)-i-1].val
        return m
            
                