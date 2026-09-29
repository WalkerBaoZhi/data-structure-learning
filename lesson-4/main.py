import json
import os
from collections import defaultdict
import argparse # 可以用sys.argv但是想学个nb一点的
import random

# 数据的读入和处理
def read(infile):
    # 建立一个字典
    d = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    # 读入训练文件
    with open(infile,'r',encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if not line: continue
            t = list(line)
            # 写入d
            for i in range(len(t)-2):
                w1,w2,w3 = t[i],t[i+1],t[i+2]
                d[w1][w2][w3]+=1
    # 写入json
    with open("data.json","w",encoding="utf-8") as f:
        json.dump(to_usual_dict(w1,w2,w3,d),f,ensure_ascii=False,indent=2)
    

# 转换成普通字典
def to_usual_dict(x,y,z,ori_dict):
    usual_d = {
        x: {
            y: dict(sc)
            for y,sc in st.items()
        }
        for x,st in ori_dict.items()
    }
    return usual_d

def open_json(data):
    with open(data,"r",encoding="utf-8") as f:
        return json.load(f)

def get_start_word(table,start=None):
    if len(start)>=2:
        w1,w2=start[-2],start[-1]
        return w1,w2,start
    elif len(start) == 1:
        w1 = start
        w2 = random.choice(list(table[w1].keys()))
        return w1,w2,w1+w2
    w1 = random.choice(list(table.keys()))
    w2 = random.choice(list(table[w1].keys()))
    return w1,w2,w1+w2

def generate(table,start,max_length,seed):
    random.seed(seed)
    w1,w2,res = get_start_word(table,start)
    # 下面需要append需要把res转为list
    res_ch = list(res)
    while len(res)<=max_length:
        if w1 not in table or w2 not in table[w1]:
            break
        # 最后一层字典
        sc = table[w1][w2]
        if not sc:
            break
        ch = list(sc.keys())
        weight = list(sc.values())
        # 核心：按权重选择
        gen_char = random.choices(ch,weights=weight,k=1)[0]
        res_ch.append(gen_char)
        w1,w2 = w2,gen_char
    return "".join(res_ch)


def main ():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command")
    # 解析学习命令
    # python3 main.py learn input.file --output xxx.xxx (default is data.json)
    tui_learn = sub.add_parser("learn")
    tui_learn.add_argument("input")
    tui_learn.add_argument("output",default="data.json")

    # 生成
    # python3 main.py generate --use xxx.file --start "你好" --length 200 --seed 100
    tui_gen = sub.add_parser("generate")
    tui_gen.add_argument("--use",default="data.json")
    tui_gen.add_argument("--start",default=None) # 默认从没有开头开始
    tui_gen.add_argument("--length",type=int,default=300) # max gen lehgth
    tui_gen.add_argument("--seed",type=int,default=None) # seed for random

    args = parser.parse_args()

    if args.command == "learn":
        # 如果学习扒拉扒拉的代码
        os.system("clear && ls -alh")
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        file = str(input("输入你的学习文件路径"))
        read(file)

        
    elif args.command == "generate":
        # 如果生成扒拉扒拉的代码
        data = open_json(args.use)
        print(generate(data,args.start,args.length,args.seed))
    else:
        print("参数过少")



if __name__ == "__main__":
    main()
