class Node:
    def __init__(self):
        self.val = 0
        self.next = None 

n1 = Node()
n1.val = 3

n2 = Node()
n2.val = 2
n1.next = n2

n3 = Node()
n3.val = 5
n2.next = n3

print(n1.val)
print(n1.next.val)

print(n1.next.next.val)

