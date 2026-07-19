class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
#Adds a new node containing data at the beginning of the list.
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
#Adds a new node containing data at the end of the list.
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

#Deletes the first node found containing the target data.
    def delete(self, data):
        if not self.head:
            return False
        
        if self.head.data == data:
            self.head = self.head.next
            return True
            
        current = self.head
        while current.next and current.next.data != data:
            current = current.next
            
        if current.next:
            current.next = current.next.next
            return True
        return False

#Reverses the linked list in-place (O(n) time, O(1) space).
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
#Detects if a cycle exists
    def has_cycle(self): 
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

#Enables iterating over the values directly using loops
    def __iter__(self):
        current = self.head
        while current:
            yield current.data
            current = current.next

#Provides a clean visual representation of the linked list
    def __repr__(self):
        elements = [str(item) for item in self]
        return " -> ".join(elements) if elements else "Empty List"

# ==================== TEST CASES ====================
def run_linked_list_tests():
    print("--- Running Linked List Tests ---")
    print(list(LinkedList()))  # Should print "Empty List"
    # Test 1: Prepend
    ll = LinkedList()
    ll.prepend(10)
    ll.prepend(5)
    assert list(ll) == [5, 10], f"Test 1 Failed: {list(ll)}"
    print(f"After prepend: {ll}")  # Should print "5 -> 10"
    
    # Test 2: Append
    ll.append(15)
    assert list(ll) == [5, 10, 15], f"Test 2 Failed: {list(ll)}"
    print(f"After append: {ll}")  # Should print "5 -> 10 -> 15"
    
    # Test 3: Delete middle element
    ll.delete(10)
    assert list(ll) == [5, 15], f"Test 3 Failed: {list(ll)}"
    print(f"After deleting 10: {ll}")  # Should print "5 -> 15"
    
    
    # Test 4: Delete head element
    ll.delete(5)
    assert list(ll) == [15], f"Test 4 Failed: {list(ll)}"
    print(f"After deleting 5: {ll}")  # Should print "15"
    # Test 5: Delete non-existent element
    success = ll.delete(99)
    assert success is False, "Test 5 Failed: Should return False for non-existent deletion"
    print(f"After trying to delete 99: {ll}")  # Should print "15"

    # Test 6: Reverse
    ll2 = LinkedList()
    ll2.append(1)
    ll2.append(2)
    ll2.append(3)
    ll2.reverse()
    assert list(ll2) == [3, 2, 1], f"Test 6 Failed: {list(ll2)}"
    print(f"After reversing: {ll2}")  # Should print "3 -> 2 -> 1"

    # Test 7: Cycle detection (No cycle)
    assert ll2.has_cycle() is False, "Test 7 Failed: Detected a cycle where none exists"
    print(f"Cycle detection (No cycle): {ll2.has_cycle()}")  # Should print "False"

    # Test 8: Cycle detection (With cycle)
    # Intentionally link node 1 back to node 3
    node_3 = ll2.head
    node_2 = node_3.next
    node_1 = node_2.next
    node_1.next = node_3 # Forms cycle: 3 -> 2 -> 1 -> 3
    assert ll2.has_cycle() is True, "Test 8 Failed: Failed to detect existing cycle"
    print(f"Cycle detection (With cycle): {ll2.has_cycle()}")  # Should print "True"

    print("All 8 Linked List tests passed successfully!")

if __name__ == "__main__":
    run_linked_list_tests()