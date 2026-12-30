1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
8        if head is None:
9            return None
10        odd=head
11        even=odd.next
12        evenhead=odd.next
13        while even is not None and even.next is not None:
14            odd.next=even.next
15            odd=odd.next
16            even.next=odd.next
17            even=even.next
18        odd.next=evenhead
19        return head
20        