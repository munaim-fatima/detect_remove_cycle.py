class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
    def display(self):
        temp = self.head
        visited = set()
        while temp:
            if temp in visited:  
                print(f"{temp.data} -> ... (cycle detected)")
                return
            print(temp.data, end=" -> ")
            visited.add(temp)
            temp = temp.next
        print("null")
    def create_cycle(self, index):
        if not self.head:
            return
        temp = self.head
        start_node = None
        count = 0
        last = None
        while temp:
            if count == index:
                start_node = temp
            last = temp
            temp = temp.next
            count += 1
        if last:
            last.next = start_node 
    def detect_and_remove_cycle(self):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break
        else:
            print("No cycle detected")
            return
        print("Cycle detected")
        slow = self.head
        prev = None  
        while slow != fast:
            prev = fast
            slow = slow.next
            fast = fast.next
        prev.next = None
        print("Cycle removed")
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
print("Input List:")
ll.display()
ll.create_cycle(1)
print("Input List with Cycle:")
ll.detect_and_remove_cycle()
print("Output after Cycle Removal:")
ll.display()