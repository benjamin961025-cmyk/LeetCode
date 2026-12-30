1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
8        dummy=ListNode(0)
9        curr=ListNode(0)
10        dummy.next=head
11        while head is not None:
12            if head.next is not None and head.val==head.next.val:
13                curr.next=head.next
14                curr=curr.next
15                head.next=curr.next
16                curr=ListNode(0)
17            else:
18                head=head.next
19        dummy=dummy.next
20        return dummy
21
22            
23                
24            
25
26
27        