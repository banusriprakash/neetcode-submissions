# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        ans=[]
        for ls in lists:
            tmp=ls
            while tmp is not None:
                ans.append(tmp.val)
                tmp=tmp.next
            

        print(ans.sort())

        dum=ListNode(-1)
        tm=dum
        for va in ans:
            tm.next=ListNode(va)
            tm=tm.next
        return dum.next
        