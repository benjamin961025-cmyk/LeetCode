1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        list=[]
4        for i in s:
5            if i.isalnum():
6                list.append(i)
7        listnew=.join(list).lower()
8        l=0
9        r=len(listnew)-1
10        check=0
11        while l<r:
12            if listnew[l]!=listnew[r]:
13                check=1
14                return False 
15            l+=1
16            r-=1
17        if check==0:
18            return True