class Stack:
    def __init__(self):
        self.stack = []  # internal list to store stack elements

    # Push operation
    def push(self, item):
        self.stack.append(item)
        print(f"Pushed {item} onto the stack.")

    # Pop operation
    def pop(self):
        if not self.is_empty():
            item = self.stack.pop()
            print(f"Popped {item} from the stack.")
            return item
        else:
            print("Stack is empty. Cannot pop.")
            return None

    # Peek (view top element)
    def peek(self):
        if not self.is_empty():
            print(f"Top element is: {self.stack[-1]}")
            return self.stack[-1]
        else:
            print("Stack is empty.")
            return None

    # Check if stack is empty
    def is_empty(self):
        return len(self.stack) == 0

    # Display stack contents
    def display(self):
        if not self.is_empty():
            print("Stack contents (top → bottom):", self.stack[::-1])
        else:
            print("Stack is empty.")


# Example usage
s = Stack()

s.push(10)
s.push(20)
s.push(30)
s.display()

s.peek()

s.pop()
s.display()



