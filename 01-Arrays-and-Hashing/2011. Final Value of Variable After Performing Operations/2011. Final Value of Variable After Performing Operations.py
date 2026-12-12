1class Solution:
2    def finalValueAfterOperations(self, o: list[str]) -> int:
3        a=0
4        for i in o:
5            if i==--X or i==X--:
6                a-=1
7            if i==X++ or i==++X:
8                a+=1
9        return a
10        