
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev 
        
    def swap(self, a, b):
        if a == b:
            return
        prev1 = prev2 = None
        node1 = node2 = self.head
        while node1 and node1.data != a:
            prev1 = node1
            node1 = node1.next
        while node2 and node2.data != b:
            prev2 = node2
            node2 = node2.next
        if node1 is None or node2 is None:
            return
        if node1.next == node2:
            if prev1:
                prev1.next = node2
            else:
                self.head = node2

            node1.next = node2.next
            node2.next = node1
        elif node2.next == node1:
            if prev2:
                prev2.next = node1
            else:
                self.head = node1
            node2.next = node1.next
            node1.next = node2
        else:
            if prev1:
                prev1.next = node2
            else:
                self.head = node2

            if prev2:
                prev2.next = node1
            else:
                self.head = node1
            node1.next, node2.next = node2.next, node1.next
        
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" ")
            temp = temp.next

n = int(input("Enter number of plants: "))
ll = LinkedList()
values = list(map(int, input("Enter the value of plants: ").split()))
for x in values:
    ll.insert(x)

a, b = map(int, input("Enter the plants to be swapped: ").split())
ll.reverse()
ll.swap(a, b)
ll.display()
