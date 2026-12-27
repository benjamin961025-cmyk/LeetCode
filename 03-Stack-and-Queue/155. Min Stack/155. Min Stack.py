1class MinStack:
2
3    def __init__(self):
4        self.stack=[]
5
6    def push(self, value: int) -> None:
7        if len(self.stack)==0:
8            mini=value
9        else:
10            mini=min(self.stack[-1][1],value)
11        self.stack.append((value,mini))
12
13    def pop(self) -> None:
14        self.stack.pop()
15
16    def top(self) -> int:
17        return self.stack[-1][0]
18
19    def getMin(self) -> int:
20        return self.stack[-1][1]
21
22
23# Your MinStack object will be instantiated and called as such:
24# obj = MinStack()
25# obj.push(value)
26# obj.pop()
27# param_3 = obj.top()
28# param_4 = obj.getMin()