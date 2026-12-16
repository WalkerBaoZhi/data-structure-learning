import argparse
import os
import random

# 读入地点和边
def read_file(file_name):
    edges = []
    with open(file_name,"r",encoding="utf-8") as f:
        n,m = map(int,f.readline().split())
        cities = f.readline().split()
        city_id = {name:i for i,name in enumerate(cities)}
        if n < 1 or len(cities)!=n or len(city_id)!=n:
            raise ValueError("地点数量不对或者有重名")
        if m < 0:
            raise ValueError("边数不能为负数")

        for i in range(m):
            data = f.readline().split()
            if len(data)!=3:
                raise ValueError(f"第{i+3}行数据不完整")
            a,b,cost = data
            if a not in city_id or b not in city_id:
                raise ValueError(f"第{i+3}行有不存在的地点")
            cost = int(cost)
            if cost < 0:
                raise ValueError("铺设成本不能为负数")
            edges.append((cost,city_id[a],city_id[b]))
        if f.read().strip():
            raise ValueError("文件中有多余的数据")
    return cities,edges

def kruskal(n,edges):
    fa = list(range(n))
    res = []
    total = 0

    # 并查集，找根节点
    def find(x):
        while fa[x]!=x:
            fa[x] = fa[fa[x]]
            x = fa[x]
        return x

    # 成本放在元组的第一位，直接排序
    edges.sort()
    for cost,a,b in edges:
        x,y = find(a),find(b)
        if x == y:
            continue
        fa[x] = y
        res.append((a,b,cost))
        total += cost
        if len(res) == n-1:
            break

    if len(res)!=n-1:
        return None
    return res,total

def write_file(file_name,cities,result):
    with open(file_name,"w",encoding="utf-8") as f:
        if result is None:
            f.write("无法连接所有地点\n")
            return
        res,total = result
        f.write("最优铺设方案：\n")
        for a,b,cost in res:
            f.write(f"{cities[a]} {cities[b]} {cost}\n")
        f.write(f"总成本：{total}\n")

# 自动生成测试数据
def gen_data(file_name,n,m,seed=None):
    if n < 1 or not n-1 <= m <= n*(n-1)//2:
        raise ValueError("地点数至少为1，边数应在n-1到n*(n-1)//2之间")
    rand = random.Random(seed)
    cities = [f"地点{i}" for i in range(n)]

    # 每个新地点和前面的一个地点相连，保证连通
    edges = [(rand.randrange(i),i) for i in range(1,n)]
    used = set(edges)

    # 边比较多的时候直接从剩下的边里面抽，避免重复抽到同一条边
    if m > n*(n-1)//4 and m > len(edges):
        left = [(a,b) for a in range(n) for b in range(a+1,n)
                if (a,b) not in used]
        edges.extend(rand.sample(left,m-len(edges)))
    else:
        while len(edges) < m:
            a,b = sorted(rand.sample(range(n),2))
            if (a,b) in used:
                continue
            used.add((a,b))
            edges.append((a,b))

    with open(file_name,"w",encoding="utf-8") as f:
        f.write(f"{n} {m}\n")
        f.write(" ".join(cities)+"\n")
        for a,b in edges:
            f.write(f"{cities[a]} {cities[b]} {rand.randint(1,100)}\n")

def main():
    parser = argparse.ArgumentParser(description="城市地下光纤网最优铺设规划")
    parser.add_argument("-g","--generate",nargs=2,type=int,metavar=("N","M"),
                        help="生成N个地点，M条边的测试数据")
    parser.add_argument("--seed",type=int,help="随机数种子")
    parser.add_argument("input",nargs="?",default="input.txt",help="输入文件路径")
    parser.add_argument("output",nargs="?",default="output.txt",help="输出文件路径")
    args = parser.parse_args()

    try:
        if args.generate:
            n,m = args.generate
            gen_data(args.input,n,m,args.seed)
            print("生成测试数据：",args.input)
            return

        cities,edges = read_file(args.input)
        if os.path.exists(args.output) and os.path.samefile(args.input,args.output):
            parser.error("输入文件和输出文件不能相同")
        result = kruskal(len(cities),edges)
        write_file(args.output,cities,result)
        if result is None:
            print("无法连接所有地点")
        else:
            print("总成本：",result[1])
        print("输出文件：",args.output)
    except (OSError,ValueError) as e:
        parser.error(str(e))

if __name__ == "__main__":
    main()
