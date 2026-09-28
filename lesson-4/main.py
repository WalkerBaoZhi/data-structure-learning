import json
import os
from collections import defaultdict

# 数据的读入和处理
def read(infile):
    # 建立一个字典
    d = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    # 读入训练文件
    with open(infile,'r',encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if not line: continue
            # 采用lambda代替def
            t = list(line)
            # if len(t)<2: continue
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


def main ():
    # 如果学习扒拉扒拉的代码
    os.system("clear && ls -alh")
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    file = str(input("输入你的学习文件路径"))
    read(file)




if __name__ == "__main__":
    main()
