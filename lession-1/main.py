data = [
    [0,0,0],
    [0,0,0],
    [0,0,0],
]
is_win=-1
cnt=0

def print_board():
    print(f"-------")
    print(f"|{data[0][0]}|{data[0][1]}|{data[0][2]}|")
    print(f"|{data[1][0]}|{data[1][1]}|{data[1][2]}|")
    print(f"|{data[2][0]}|{data[2][1]}|{data[2][2]}|")
    print(f"-------")

def user_input():
    global cnt
    if cnt%2==0:
        print(f"A(use 1) plz input your location e.g. row column")
        x,y=map(int,input().split())
        if x not in range(1,4) or y not in range(1,4):
            print(f"illegal value, plz input again")
        x-=1
        y-=1
        data[x][y]=1
        check()
    else:
        print(f"B(use 2) plz input your location e.g. row column")
        x,y=map(int,input().split())
        if x not in range(1,4) or y not in range(1,4):
            print(f"illegal value, plz input again")
        x-=1
        y-=1
        data[x][y]=2
        check()
    cnt+=1

def for_sum():
    # row
    for i in range(0,3):
        if data[i][0]+data[i][1]+data[i][2]==3:
            return 1
        elif data[i][0]+data[i][1]+data[i][2]==6:
            return 0
    # column
    for i in range(0,3):
        if data[0][i]+data[1][i]+data[2][i]==3:
            return 1
        elif data[0][i]+data[1][i]+data[2][i]==6:
            return 0
    return -1

def check():
    global is_win
    if for_sum()==1:
        is_win=1
    elif for_sum()==0:
        is_win=0


def main():
    while is_win==-1:
        print_board()
        user_input()
    if is_win==1:
        print(f"A win")
    elif is_win==0:
        print(f"B win")
    

if __name__ == "__main__":
    main()