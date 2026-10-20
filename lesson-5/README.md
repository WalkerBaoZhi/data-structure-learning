# 第五次作业

## 树的基础知识

### 树的定义

```py
class node:
    def __init__(self,value):
        self.value = value # 结构体？
        self.child = [] # 留给子节点的空列表，子节点存到这个列表里面
```

### 树的调用和管理

```py
a = node("A")
b = node("B")
c = node("C")
```

这样就给node里面存进去了三个节点a b c ，但是这三个节点是独立的根节点

```txt
a b c
```

我们要让他们形成一棵树需要用到

```py
a.child.append(b)
a.child.append(c)
```

这样就可以让b和c变成a的子节点

```txt
     a
    / \
   b   c
```

## 正文

设立棋盘
```text
board[0,1,2,
      3,4,5,
      6,7,8]
```

建立一个结构体？类似的东西吧。。

```py
class Node:
    def __init__(self, board, player, move=None):
        self.board = board
        self.player = player
        self.move = move
        self.child = []
        self.res = None
        self.win1 = 0
        self.win2 = 0
```

检查棋盘的函数，检查存在LINES即获胜条件列表里面的棋局是否存在

```py
def check_res(board):
    for a,b,c in LINES:
        tt = board[a]
        if tt!=0 and tt == board[b] == board[c]:
            return tt
        # 棋盘满了但是不分胜负
    if all(t!=0 for t in board):
        return 0
    return None
```

> 比如说 012全是X就返回tt也就是对应的玩家编号

然后通过DFS实现对树的遍历

```py
def build_tree(board, player, move=None):
    node = Node(board, player, move)
    result = check_res(board)

    if result is not None:
        # 阶段3：叶结点标注胜负
        node.res = result
        if result == 1:
            node.win1 = 1
        elif result == 2:
            node.win2 = 1
        # result==0 平局时 win1、win2 保持 0
        return node

    # 阶段2：非叶结点，枚举所有空位生成子结点
    for pos in range(9):
        if board[pos] == 0:
            new_board = list(board)
            new_board[pos] = player
            child = build_tree(tuple(new_board), 3 - player, pos)
            node.child.append(child)

            # 阶段4：后序统计子树中玩家1、玩家2的胜叶数
            node.win1 += child.win1
            node.win2 += child.win2

    return node
```

主要算法就结束了，剩下就是一些旁枝末节的东西

画棋盘
```py
def print_board(board):
    os.system("cls" if os.name == "nt" else "clear")
    sym = {0:".",1:"X",2:"O"}
    for r in range(3):
        row = []
        for c in range(3):
            row.append(sym[board[r*3+c]])
        print(" " + " | ".join(row))
        if r < 2:
            print("---+---+---")
    print()
```


玩家下棋，推进这个树

```py
def user_mv(node):
    while True:
        try:
            s = input("玩家(X)输入 行 列（1~3，例如 2 2）：").strip()
            x,y = map(int, s.split())
        except:
            print("输入格式错误，重新输入")
            continue

        if x not in range(1,4) or y not in range(1,4):
            print("超出范围，重新输入")
            continue

        pos = (x-1)*3 + (y-1)
        if node.board[pos] != 0:
            print("该位置已有棋子，重新输入")
            continue

        for child in node.child:
            if child.move == pos:
                return child

        print("找不到子结点")
        return None
```

电脑下棋

```py
def computer_move(node):
    best = None
    best_key = None

    for child in node.child:
        if child.win2 > 0 and child.win1 == 0:
            key = (2, child.win2 - child.win1)
        elif child.win1 == 0:
            key = (1, child.win2 - child.win1)
        else:
            key = (0, child.win2 - child.win1)

        if best_key is None or key > best_key:
            best_key = key
            best = child

    return best
```

主程序

```py

def main():
    print("初始化")
    root = build_tree((0,)*9, 1)
    print("按回车开始")
    input()

    node = root

    while node.res is None:
        print_board(node.board)

        if node.player == 1:
            node = user_move(node)
            if node is None:
                return
        else:
            print("电脑(O)落子……")
            child = computer_move(node)
            pos = child.move
            r, c = pos//3 + 1, pos%3 + 1
            print(f"电脑落子在 {r} {c}")
            node = child

    print_board(node.board)

    if node.res == 1:
        print("玩家(X)获胜！")
    elif node.res == 2:
        print("电脑(O)获胜！")
    else:
        print("平局！")


if __name__ == "__main__":
    main()
```