import os

LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

class Node:
    def __init__(self, board, player, move=None):
        self.board = board
        self.player = player
        self.move = move
        self.child = []
        self.res = None
        self.win1 = 0
        self.win2 = 0


def check_res(board):
    for a,b,c in LINES:
        tt = board[a]
        if tt!=0 and tt == board[b] == board[c]:
            return tt
        # 棋盘满了但是不分胜负
    if all(t!=0 for t in board):
        return 0
    return None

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


def print_board(board):
    os.system("clear")
    sym = {0:".",1:"X",2:"O"}
    for r in range(3):
        row = []
        for c in range(3):
            row.append(sym[board[r*3+c]])
        print(" " + " | ".join(row))
        if r < 2:
            print("---+---+---")
    print()

def user_move(node):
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

def computer_move(node):
    best = None
    best_key = None

    for child in node.child:
        if child.win2 > 0 and child.win1 == 0:
            # 电脑必胜分支：存在电脑赢叶结点，且玩家不可能赢
            key = (2, child.win2 - child.win1)
        elif child.win1 == 0:
            # 至少不败：该子树中玩家不存在获胜终局
            key = (1, child.win2 - child.win1)
        else:
            # 玩家可能赢，尽量选电脑胜叶多、玩家胜叶少的分支
            key = (0, child.win2 - child.win1)

        if best_key is None or key > best_key:
            best_key = key
            best = child

    return best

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