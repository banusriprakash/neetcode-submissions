# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ls1=[]
        ls2=[]

        tmp1=l1
        tmp2=l2

        while tmp1!=None:
            ls1.append(tmp1.val)
            tmp1=tmp1.next

        while tmp2!=None:
            ls2.append(tmp2.val)
            tmp2=tmp2.next

        print(ls1)
        print(ls2)

        ans=[]
        carry=0

        for v1,v2 in zip_longest(ls1,ls2,fillvalue=0):
                tot=v1+v2+carry
                ans.append(tot%10)
                carry=tot//10

        if carry>0:
            ans.append(carry)

        dum=ListNode(-1)
        tmp=dum

        for v in ans:
            tmp.next=ListNode(v)
            tmp=tmp.next

        return dum.next 
        