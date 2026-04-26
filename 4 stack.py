from collections import deque

stack = []
stack.append('A')
stack.append('B')
stack.append('C')
print(f"Stack after push: {stack}")

last_item = stack.pop()
print(f"Popped item: {last_item}")
print(f"Stack after first pop: {stack}")

second_last_item = stack.pop()
print(f"Popped item: {second_last_item}")
print(f"Stack after second pop: {stack}")

queue = deque(["person1", "person2", "person3"])
queue.append("person4")
print(f"Queue after enqueue: {list(queue)}")

first_item = queue.popleft()
print(f"Dequeued item: {first_item}")
print(f"Queue after dequeue: {list(queue)}")

second_item = queue.popleft()
print(f"Dequeued item: {second_item}")
print(f"Queue after second dequeue: {list(queue)}")

my_tuple = (10, "hello", 3.14, 'A')
print(f"Full Tuple: {my_tuple}")
print(f"First element: {my_tuple[0]}")
print(f"Last element: {my_tuple[-1]}")

coordinates = (10, 20) 
x, y = coordinates      
print(f"X coordinate: {x}, Y coordinate: {y}")
