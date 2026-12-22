class Node:
    def __init__(self, val):
        self.val = val 
        self.next = None

class MyLinkedlinkedList:
    # linkedList: 3 -> 5 -> None
    linkedList = None
    size = 0

    def get(self, index: int) -> int:
        pass

    def addAtHead(self, val: int) -> None:
        self.size += 1
        newNode = Node(val)

        newNode.next = self.linkedList
        self.linkedList = newNode

    def addAtTail(self, val: int) -> None:
        print("Pass") 

    def addAtIndex(self, index: int, val: int) -> None:
        print("Pass") 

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
# param_1 = obj.get(0)
# print(param_1)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
