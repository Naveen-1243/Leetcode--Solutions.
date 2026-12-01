# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        res=[]
        cur=head
        while cur:
            res.append(cur.val)
            cur=cur.next
        
        stack=[res[-1]]
        maxi=stack[-1]
        ans=[maxi]
        for i in range(len(res)-2,-1,-1):
            if res[i]>=maxi:
                ans.append(res[i])
                maxi=res[i]
        
        x=ans[::-1]
        
        dummy=ListNode(0)
        cur=dummy

        for i in x:
            cur.next=ListNode(i)
            cur=cur.next
        return dummy.next