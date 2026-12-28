1# The guess API is already defined for you.
2# @param num, your guess
3# @return -1 if num is higher than the picked number
4#          1 if num is lower than the picked number
5#          otherwise return 0
6# def guess(num: int) -> int:
7
8class Solution:
9    def guessNumber(self, n: int) -> int:
10        left=1
11        right=n
12        while right>=left:
13            mid=(left+right)//2
14            a=guess(mid)
15            if a==-1:
16                right=mid-1
17            elif a==1:
18                left=mid+1
19            else:
20                return mid
21        