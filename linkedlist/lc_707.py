class Node:
    val = 0
    next = None 
    def __init__(self, value):
        self.val = value



class MyLinkedList:

    def __init__(self):
        # n1 = Node(5)
        # n2 = Node(1)
        # n3 = Node(3)
        # n1.next = n2 
        # n2.next = n3

        # # n1 -> n2 -> n3
        # # 5  -> 1  -> 3

        self.list = None 
        self.size = 0
        

    def get(self, index: int) -> int:
        head = self.list 
        if(index >= self.size):
            return -1
        if(index==0):
            return head.val 

        i = 0
        head = self.list
        while(i<index):
            head = head.next
            i += 1
        return head.val 

    def addAtHead(self, val: int) -> None:
        self.size += 1
        head = self.list
        if(head == None):
            head = Node(val)
        else:
            n = Node(val)
            n.next = head
            head = n 

    def addAtTail(self, val: int) -> None:
        print("Pass") 

    def addAtIndex(self, index: int, val: int) -> None:
        print("Pass") 

    def deleteAtIndex(self, index: int) -> None:
        print("Pass") 
        


# Your MyLinkedList object will be instantiated and called as such:
obj = MyLinkedList()
obj.addAtHead(3)
obj.addAtHead(5)
obj.addAtHead(1)
print(obj.size)
param_1 = obj.get(0)
print(param_1)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
