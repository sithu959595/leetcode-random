# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        cur=head
        evenhead=eventail=oddhead=oddtail=None
        index=1
        while(cur):
            # nxt=cur.next    
            if(index%2==0):  #even
                if(not eventail): #beginning
                    eventail=cur
                    evenhead=cur #fixed
                else:              #mix
                    eventail.next=cur
                    eventail=cur
            else:      #odd
                if(not oddtail):  #beginning
                    oddtail=cur
                    oddhead=cur #fixed
                else:          #mix
                    oddtail.next=cur
                    oddtail=cur
            index+=1
            cur=cur.next    
        if(oddtail):
            oddtail.next=None
        if(eventail):
            eventail.next=None
        if(oddtail):
            oddtail.next=evenhead
        return oddhead
