# implement queue w/ 2 stacks
# 1 x: enqueue x into end, 2: dequeue 3: print elmt at front of queue

class MyQueue(object):
    def __init__(self):
        # is it like, one stack is normal stack, but the other somehow reverses the indices so it's fifo instead of lifo? 
        self.stack_in = []
        self.stack_out = []
        
    def peek(self):
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        
        return self.stack_out[-1]
        
    # pop from stack in, append to stack out, reverse order so oldest is at top of stack out
    def pop(self):
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        
        return self.stack_out.pop()
        
        
    def put(self, value):
        self.stack_in.append(value)
        

queue = MyQueue()
t = int(input())
for line in range(t):
    values = map(int, input().split())
    values = list(values)
    if values[0] == 1:
        queue.put(values[1])        
    elif values[0] == 2:
        queue.pop()
    else:
        print(queue.peek())