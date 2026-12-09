class Node:
    val = 0
    next = None 
    def __init__(self, value=0):
        self.val = value

n1 = Node()
print(n1.val)


n2 = Node(4)
print(n2.val)
