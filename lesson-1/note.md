# 第一次作业

## 引言

采用终端的方式进行交互，建立一个二维数组作为棋盘，采用分块函数编写调用简单

## 正文

### 变量的定义声明

```py
data = [
    [0,0,0],
    [0,0,0],
    [0,0,0],
]
is_win = -1
cnt = 0
```

is_win存在三种状态

- -1 == 正在进行
- 0/1 == A或者B获胜
- 2 == 平局

## 打印棋盘

```py
def print_board():
    os.system("clear")
    print(f"-------")
    print(f"|{data[0][0]}|{data[0][1]}|{data[0][2]}|")
    print(f"|{data[1][0]}|{data[1][1]}|{data[1][2]}|")
    print(f"|{data[2][0]}|{data[2][1]}|{data[2][2]}|")
    print(f"-------")
```

## 处理用户输入

```py
def user_input():
    global cnt
    while True:
        if cnt % 2 == 0:
            print(f"A(use 1) plz input your location e.g. row column")
            x,y = map(int,input().split())
            player=1
        else:
            print(f"B(use 2) plz input your location e.g. row column")
            x,y = map(int,input().split())
            player=2

        if x not in range(1,4) or y not in range(1,4):
            print(f"illegal value, plz input again")
            continue
        x-=1
        y-=1
        if data[x][y] != 0:
            print(f"this location is already used, plz input again")
            continue
        data[x][y] = player
        cnt+=1
        check()
        break
```

包含了检测输入是否合法

## 判断并写入

```py
def for_sum():
    # row
    for i in range(0,3):
        if data[i][0] + data[i][1] + data[i][2] == 3 and data[i][0] == data[i][1] == data[i][2]:
            return 1
        elif data[i][0] + data[i][1] + data[i][2] == 6 and data[i][0] == data[i][1] == data[i][2]:
            return 0

    # column
    for i in range(0,3):
        if data[0][i] + data[1][i] + data[2][i] == 3 and data[0][i] == data[1][i] == data[2][i]:
            return 1
        elif data[0][i] + data[1][i] + data[2][i] == 6 and data[0][i] == data[1][i] == data[2][i]:
            return 0

    # dui jiao xian
    if data[0][0] + data[1][1] + data[2][2] == 3 and data[0][0] == data[1][1] == data[2][2]:
        return 1
    elif data[0][0] + data[1][1] + data[2][2] == 6 and data[0][0] == data[1][1] == data[2][2]:
        return 0

    if data[0][2] + data[1][1] + data[2][0] == 3 and data[0][2] == data[1][1] == data[2][0]:
        return 1
    elif data[0][2] + data[1][1] + data[2][0] == 6 and data[0][2] == data[1][1] == data[2][0]:
        return 0

    return -1

def check():
    global is_win

    result = for_sum()

    if result == 1:
        is_win = 1
    elif result == 0:
        is_win = 0
    elif cnt == 9:
        is_win = 2
```

采用最传统的方法进行，检测行/列/对角线的是否能构成获胜条件或者平局

## 主函数

```py
def main():
    while is_win == -1:
        print_board()
        user_input()

    print_board()

    if is_win == 1:
        print(f"A win")
    elif is_win == 0:
        print(f"B win")
    elif is_win == 2:
        print(f"draw")
```

## changing log

- 修复了上一版的判断逻辑
- 美化了排版