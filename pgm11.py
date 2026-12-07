class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
def findPairs(head,target):
    if not head:
        return
    left=head
    right=head
    while right.next:
        right=right.next
    while left!=right and right.next!=left:
        total=left.data+right.data
        if total==target:
            print(left.data,right.data)
            left=left.next
            right=right.prev
        elif total<target:
            left=left.next
        else:
            right=right.prev
head=Node(1)
n2=Node(2)
n3=Node(4)
n4=Node(5)
n5=Node(6)
head.next=n2
n2.prev=head
n2.next=n3
n3.prev=n2
n3.next=n4
n4.prev=n3
n4.next=n5
n5.prev=n4
findPairs(head,7)