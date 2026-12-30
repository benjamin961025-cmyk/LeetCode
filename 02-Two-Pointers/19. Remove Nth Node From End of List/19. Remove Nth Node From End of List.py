1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
8        curr=head
9        count=0
10        while curr is not None:
11            count+=1
12            curr=curr.next
13        a=count-n
14        curr=head
15        if count==1:
16            return None
17        else:
18            while curr is not None:
19                a-=1
20                if a<0:
21                    head=head.next
22                    break
23                elif a==0:
24                    curr.next=curr.next.next
25                    break
26                curr=curr.next
27        return head
28
29        