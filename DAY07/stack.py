class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def __len__(self):
        return len(self.items)


# --- QUEUE IMPLEMENTATION (Doubly Linked Queue) ---
class QueueNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class Queue:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self, val):
        new_node = QueueNode(val)
        if not self.tail:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def pop_left(self):
        if not self.head:
            raise IndexError("Pop from empty queue")
        val = self.head.data
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        else:
            self.tail = None
        self._size -= 1
        return val

    def pop_right(self):
        if not self.tail:
            raise IndexError("Pop from empty queue")
        val = self.tail.data
        self.tail = self.tail.prev
        if self.tail:
            self.tail.next = None
        else:
            self.head = None
        self._size -= 1
        return val

    def peek_left(self):
        return self.head.data if self.head else None

    def peek_right(self):
        return self.tail.data if self.tail else None

    def is_empty(self):
        return self._size == 0

    def __len__(self):
        return self._size


# --- PROBLEM 1: Balanced Brackets ---
def is_balanced(s: str) -> bool:
    stack = Stack()
    mapping = {")": "(", "}": "{", "]": "["}
    
    for char in s:
        if char in mapping.values():
            stack.push(char)
        elif char in mapping:
            if stack.is_empty() or stack.pop() != mapping[char]:
                return False
    return stack.is_empty()


# --- PROBLEM 2: Maximum Sliding Window Sum of size k ---
def max_sliding_window_sum(nums: list, k: int) -> int:
 
    if not nums or k <= 0 or k > len(nums):
        return 0
        
    q = Queue()
    current_sum = 0
    
    # Build first window
    for i in range(k):
        q.append(nums[i])
        current_sum += nums[i]
        
    max_sum = current_sum
    
    # Slide the window
    for i in range(k, len(nums)):
        current_sum -= q.pop_left()  # Drop elements leaving the window
        q.append(nums[i])            # Push new elements entering the window
        current_sum += nums[i]
        max_sum = max(max_sum, current_sum)
        
    return max_sum


# ==================== TEST CASES ====================
print("\n--- Running Stack & Queue Problem Tests ---")
# Balanced Brackets Tests
assert is_balanced("{[()]}") is True
assert is_balanced("{[(])}") is False
assert is_balanced("(()") is False
print("Balanced Brackets tests passed!")

# Max Sliding Window Sum Tests (Window size k)
assert max_sliding_window_sum([2, 1, 5, 1, 3, 2], 3) == 9   # Subarray [5, 1, 3]
assert max_sliding_window_sum([1, 2, 3], 1) == 3           # Subarray [3]
assert max_sliding_window_sum([-1, -2, -3, -4], 2) == -3   # Subarray [-1, -2]
print("Sliding Window Sum tests passed!")