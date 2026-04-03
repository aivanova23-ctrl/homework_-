class Stack:
    def __init__(self):
        self.items = []
    def push(self, items):
        self.items.append(items)
    def pop(self):
        if len(self.items)==0:
            return ValueError
        else:
            self.items.pop()
    def peek(self):
        return self.items[-1]
    def __len__(self):
        return len(self.items)
    def __bool__(self):
        if len(self.items)==0:
            return False
        else:
            return True
    def __contains__(self, items):
        return items in self.items
    def __repr__(self):
        return f"Stack({self.items})"
s=Stack()
s.push(10)
s.push(20)
print(s.__bool__())
