class Node:
    def __init__(self, value):
        self.value: int = value
        self.next: "Node | None" = None
        self.prev: "Node | None" = None


def crack_pwd(instructions):
    head = Node(0)
    current_node = head
    for val in range(1, 100):
        new_node = Node(val)
        current_node.next = new_node
        new_node.prev = current_node
        current_node = new_node

    current_node.next = head
    head.prev = current_node

    current: Node = head
    while current.value != 50:
        current = current.next

    zero_count = 0

    for instruction in instructions:
        direction = instruction[0]
        distance = int(instruction[1:])

        for _ in range(distance):
            if direction == "R":
                current = current.next
            else:  # 'L'
                current = current.prev
            
            if current.value == 0:
                zero_count += 1

    return str(zero_count)
