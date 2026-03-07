from sys import argv

class DoublyLinkedNode:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self, iterable):
        nodes = [DoublyLinkedNode(i) for i in iterable]
        self.head = nodes[0]
        self.tail = nodes[-1]
        prev = None
        for i, node in enumerate(nodes):
            node.prev = prev
            node.next = nodes[i+1] if i + 1 < len(nodes) else None
            prev = node

def react(s: str, ignore: int = 0) -> int:
    dll = DoublyLinkedList(ord(c) for c in s if abs(ord(c) - ignore) not in (0, 32))
    node = dll.head
    pos = 0
    while node.next is not None:
        if abs(node.value - node.next.value) == 32:
            prev = node.prev
            next = node.next.next
            if next is None:
                break
            if prev is not None:
                prev.next = next
                node = prev
                pos -= 1
            else:
                node = next
            next.prev = prev
        else:
            pos += 1
            node = node.next
    if node.next is None:
        pos += 1
    return pos

def fully_react(s: str) -> int:
    return min(react(s, ch) for ch in range(ord('a'), ord('z') + 1))

text = open(argv[1]).read().strip()
print(react(text))
print(fully_react(text))
