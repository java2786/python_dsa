class Node:
    def __init__(self, val):
        self.val = val 
        self.next = None

class MyLinkedlinkedList:
    # linkedList: 3 -> 5 -> None
    linkedList = None
    size = 0

    def get(self, index: int) -> int:
        if(index<0 or index>=self.size):
            return -1
        current = self.linkedList
        for i in range(index):
            current = current.next
        return current.val

    def addAtHead(self, val: int) -> None:
        self.size += 1
        newNode = Node(val)

        newNode.next = self.linkedList
        self.linkedList = newNode

    def addAtTail(self, val: int) -> None:
        self.size += 1
        node = Node(val)
        if(self.size ==0):
            self.linkedList = node
        else:
            current = self.linkedList
            while(current.next is not None):
                current = current.next
            current.next = node 


    def addAtIndex(self, index: int, val: int) -> None:
        if(index==0):
            self.addAtHead(val)
            return
        
        self.size += 1
        node = Node(val)
        if(index>=0 and index<self.size):
            current = self.linkedList
            for i in range(index-1):
                current = current.next

            node.next = current.next
            current.next = node

    def deleteAtIndex(self, index: int) -> None:
        print("Pass") 

    def display(self) -> None:
        # 1 -> 5 -> 3 -> N
        # print(self.linkedList.val)
        # print(self.linkedList.next.val)
        # print(self.linkedList.next.next.val)
        # print(self.linkedList.next.next.next.val) 
        # print(self.linkedList.next.next.next.next.val) 
        current = self.linkedList
        while(current is not None):
            print(current.val, end=" -> ")
            current = current.next
        print("None")


        

# Your MyLinkedlinkedList object will be instantiated and called as such:
obj = MyLinkedlinkedList()
# print(obj.size)
obj.addAtHead(3)
# 3 -> N
# print(obj.size)
obj.addAtHead(5)
obj.addAtHead(7)
# print(obj.size)
# 1 -> 5 -> 3 -> N
obj.display()
obj.addAtHead(4)
obj.display()
print(f"val at -2: {obj.get(-2)}")
print(f"val at 5: {obj.get(5)}")
print(f"val at 1: {obj.get(1)}")
print(f"val at 3: {obj.get(3)}")
obj.addAtTail(8)
obj.display()
obj.addAtIndex(2, 9)
obj.addAtIndex(9, 2)
obj.addAtIndex(0, 2)
obj.display()

# param_1 = obj.get(0)
# print(param_1)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
