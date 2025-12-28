class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedList:
    def __init__(self, iterable=None):
        self.head = None
        if iterable is not None:
            for x in iterable:
                self.append(x)

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = new_node

    def to_list(self):
        res = []
        cur = self.head
        while cur is not None:
            res.append(cur.data)
            cur = cur.next
        return res

    def reverse(self):
        prev = None
        cur = self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev
        return self

    def sort(self):
        self.head = merge_sort(self.head)
        return self


def merge_sorted_heads(a, b):
    dummy = Node(0)
    tail = dummy
    while a is not None and b is not None:
        if a.data <= b.data:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next


def split_middle(head):
    if head is None or head.next is None:
        return head, None
    slow = head
    fast = head.next
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    right = slow.next
    slow.next = None
    return head, right


def merge_sort(head):
    if head is None or head.next is None:
        return head
    left, right = split_middle(head)
    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)
    return merge_sorted_heads(left_sorted, right_sorted)


def merge_sorted_lists(list_a, list_b):
    merged = LinkedList()
    merged.head = merge_sorted_heads(list_a.head, list_b.head)
    return merged


def main():
    spysok = LinkedList([7, 3, 9, 1, 5, 2])
    print("Початковий список:", spysok.to_list())

    spysok.reverse()
    print("Реверс:", spysok.to_list())

    spysok.sort()
    print("Сортування:", spysok.to_list())

    a = LinkedList([1, 4, 6, 10])
    b = LinkedList([2, 3, 7, 8, 9])
    merged = merge_sorted_lists(a, b)
    print("Злиття відсортованих:", merged.to_list())


if __name__ == "__main__":
    main()
