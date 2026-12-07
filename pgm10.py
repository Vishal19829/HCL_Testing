class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def splitList(head):
    if head is None:
        return None,None
    if head.next==head:
        return head,None
    slow=head
    fast=head
    while fast.next!=head and fast.next.next!=head:
        slow=slow.next
        fast=fast.next.next
    head1=head
    head2=slow.next
    slow.next=head1
    if fast.next==head:
        fast.next=head2
    else:
        fast.next.next=head2
    return head1,head2
def printCircular(head):
    if head is None:
        print("Empty")
        return
    current=head
    while True:
        print(current.data,end="->")
        current=current.next
        if current==head:
            break
    print("(back to head)")
head=Node(1)
head.next=Node(2)
head.next.next=Node(3)
head.next.next.next=Node(4)
head.next.next.next.next=Node(5)
head.next.next.next.next.next=head
first,second=splitList(head)
print("First half:")
printCircular(first)
print("Second half:")
printCircular(second)