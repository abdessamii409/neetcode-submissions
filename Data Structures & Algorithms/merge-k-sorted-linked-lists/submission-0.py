# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        values=[]
        for neoud in lists:
            while neoud is not None:
                values.append(neoud.val)
                neoud = neoud.next
        values.sort()

        if not values:
            return None
        head = ListNode(values[0])
        tail = head
        
        for i in range(1,len(values)):
            node = ListNode(values[i])
            tail.next = node
            tail = node
        return head
