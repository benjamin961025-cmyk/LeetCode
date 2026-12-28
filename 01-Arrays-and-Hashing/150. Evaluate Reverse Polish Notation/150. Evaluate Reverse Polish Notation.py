1class Solution:
2    def evalRPN(self, t: list[str]) -> int:
3        arr=['+','-','*','/']
4        stack=[]
5        ans=0
6        for i in range(len(t)):
7            stack.append(t[i])
8            if t[i] in arr:
9                if t[i]==arr[0]:
10                    ans=int(stack[-3])+int(stack[-2])
11                if t[i]==arr[1]:
12                    ans=int(stack[-3])-int(stack[-2])
13                if t[i]==arr[2]:
14                    ans=int(stack[-3])*int(stack[-2])
15                if t[i]==arr[3]:
16                    ans=int(int(stack[-3])/int(stack[-2]))
17                del stack[-3:]
18                stack.append(ans)
19        return int(stack[0])           
20