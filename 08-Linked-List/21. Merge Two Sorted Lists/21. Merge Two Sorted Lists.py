1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
8        dummy=ListNode(0)
9        curr=dummy
10        while list1 is not None and list2 is not None:
11            if list1.val<list2.val:
12                curr.next=list1
13                list1=list1.next
14            else:
15                curr.next=list2
16                list2=list2.next
17            curr = curr.next
18        if list1 is not None:
19            curr.next=list1
20        else:
21            curr.next=list2
22        dummy=dummy.next
23        return dummy
24     
25
26