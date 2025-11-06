x = [34,43.234,45 ,56 ,90]
x.append(100)
x.remove(34)
print (x)


#minimum value in the list soln

y= [23,40,31,69,90,43]
min_value = y[0]
for i in y:
    if i < min_value:
        min_value = i
print("Minimum value in the list is:", min_value)   

#maximum value in the list soln
max_value = y[0]
for i in y:
    if i > max_value:
        max_value = i
print("Maximum value in the list is:", max_value)   


#stack implementaton using list
stack =[]

stack.append(1)
stack.append(2)
stack.append(3)

print ("imtial stack:", stack)

#pop operation

stack.pop()
print("stack after pop operation:", stack)  


#peek operation
top =stack[-1]
print("top element of stack is:", top)

#queue implementation using list
from collections import deque       
queue = deque()     
queue.append(4)
queue.append(5)
queue.append(6)     
print("initial queue:", queue)  

#dequeue operation
queue.popleft()
print("queue after dequeue operation:", queue) 

size = len(queue)
print("size of the queue is:", size)

#isemty check
is_empty = len(queue) == 0
print("is the queue empty?:", is_empty) 





