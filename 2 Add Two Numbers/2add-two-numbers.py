# Definition for singly-linked list.
#class ListNode:
#    def __init__(self, val=0, next=None):
#        self.val = val
#        self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        out = ListNode()
        cur = out
        carry = False

        cont1 = True
        cont2 = True

        while cont1 or cont2:
            nsum = (l1.val if cont1 else 0) + (l2.val if cont2 else 0) + (1 if carry else 0)
            carry = nsum >= 10
            cur.val = nsum % 10
            l1 = (l1.next if cont1 else None)
            l2 = (l2.next if cont2 else None)
            cont1 = not not l1
            cont2 = not not l2
            if cont1 or cont2:
                ncur = ListNode()
                cur.next = ncur
                cur = ncur

        if carry:
            cur.next = ListNode(val=1)

        return out