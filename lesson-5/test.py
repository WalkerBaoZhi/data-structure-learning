class node:
    def __init__(self,value):
        self.value = value # 结构体？
        self.child = [] # 留给子节点的空列表，子节点存到这个列表里面


a = node("A")
b = node("B")
c = node("C")

a.child.append(b)
a.child.append(c)