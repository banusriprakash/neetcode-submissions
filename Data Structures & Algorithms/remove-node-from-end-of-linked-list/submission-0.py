# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        ls=[]
        tmp=head
        while tmp!=None:
            ls.append(tmp.val)
            tmp=tmp.next

        
        ls.pop(len(ls)-n)

        print(ls)

        dum=ListNode(-1)
        tmp=dum
        for v in ls:
            tmp.next=ListNode(v)
            tmp=tmp.next
        return dum.next