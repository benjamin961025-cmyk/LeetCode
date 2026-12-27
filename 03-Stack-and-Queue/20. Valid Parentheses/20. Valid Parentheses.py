1class Solution:
2    def isValid(self, s: str) -> bool:
3        stack=[]
4        a=0
5        pairs={')':'(','}':'{',']':'['}
6        for i in s:
7            if i not in pairs:
8                stack.append(i)
9            else:
10                if len(stack)==0 or stack[-1]!=pairs[i]:
11                    return False
12                stack.pop()
13        return len(stack)==0
14
15
16        