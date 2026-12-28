1class MyQueue:
2
3    def __init__(self):
4        self.stack=[]
5        self.queue=[]
6
7    def push(self, x: int) -> None:
8        self.stack.append(x)
9
10
11    def pop(self) -> int:
12        if len(self.queue)==0:
13            while len(self.stack)>0:
14                self.queue.append(self.stack.pop())
15        return self.queue.pop()
16
17    def peek(self) -> int:
18        if len(self.queue)==0:
19            while len(self.stack)>0:
20                self.queue.append(self.stack.pop())
21        return self.queue[-1]
22        
23
24    def empty(self) -> bool:
25        return len(self.queue)==0 and len(self.stack)==0
26
27
28# Your MyQueue object will be instantiated and called as such:
29# obj = MyQueue()
30# obj.push(x)
31# param_2 = obj.pop()
32# param_3 = obj.peek()
33# param_4 = obj.empty()