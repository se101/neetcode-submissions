# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode()
        totalSum = head
        temp = 0
        while l1 and l2:
            temp = l1.val + l2.val + temp
            totalSum.next = ListNode(temp % 10)
            temp = temp // 10
            totalSum = totalSum.next
            l1 = l1.next
            l2 = l2.next
        while l1:
            temp = l1.val + temp
            totalSum.next = ListNode(temp % 10)
            temp = temp // 10
            totalSum = totalSum.next
            l1 = l1.next
        while l2:
            temp = l2.val + temp
            totalSum.next = ListNode(temp % 10)
            temp = temp // 10
            totalSum = totalSum.next
            l2 = l2.next
        if temp:
            totalSum.next = ListNode(temp)
        return head.next