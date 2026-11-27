# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head.next==None or head==None:
            return
        tmp=head
        ls=[]
        while tmp!=None:
            ls.append(tmp.val)
            tmp=tmp.next

        i=0
        j=len(ls)-1
        ls2=[]
        while i<j:
            ls2.append(ls[i])
            ls2.append(ls[j])
            i=i+1
            j=j-1
            if i==j:
                ls2.append(ls[j])
        print(ls2)

        tmp1=ListNode(-1)
        hd=tmp1

        for v1 in ls2:
            print(v1)

        for v in ls2:
            tmp1.next=ListNode(v)
            tmp1=tmp1.next

        head.next=hd.next.val
        head.next=hd.next.next
        
        