data = [
    [' ',' ',' '],
    [' ',' ',' '],
    [' ',' ',' ']
]
is_win=0
count=0

def print_board():
    print(f"-------")
    print(f"|{data[0][0]}|{data[0][1]}|{data[0][2]}|")
    print(f"|{data[1][0]}|{data[1][1]}|{data[1][2]}|")
    print(f"|{data[2][0]}|{data[2][1]}|{data[2][2]}|")
    print(f"-------")

def user_input():
    if count%2==0:
        print(f"A(use x) plz input your location e.g. row column")
        x,y=map(input().split())
        x,y-=1
        data[x][y]='x'
    else:
        print(f"B(use o) plz input your location e.g. row column")
        x,y=map(input().split())
        x,y-=1
        data[x][y]='o'

def check():
    

def main():
    while is_win==0:
        print_board()
    

if __name__ == "__main__":
    main()