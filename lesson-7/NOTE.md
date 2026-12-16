# 第七次作业

## 设计输入输出文件

这次要给几个地点铺光纤，两个地点之间能不能铺，铺了要花多少钱都从文件里面读。最后把选了哪几条边以及总共花了多少钱写到另一个文件里面。

先拿4个地点试一下

input.txt

```txt
4 5
A B C D
A B 4
A C 2
B C 1
B D 5
C D 3
```

第一行的两个数分别是地点数n和边数m，第二行是n个地点的名字，后面m行每行两个地点加一个成本。地点名用空格隔开，不能重名，成本用非负整数。这里是无向图，A到B和B到A只用写一次。

为什么还要单独拿一行存地点？假如D和其他地点都没有边，光看后面几行就不知道还有个D了。

output.txt

```txt
最优铺设方案：
B C 1
A C 2
C D 3
总成本：6
```

## 读入数据

地点名可以直接写中文，但是后面要拿下标来访问，所以读入的时候顺便给每个地点编个号

```py
cities = f.readline().split()
city_id = {name:i for i,name in enumerate(cities)}
```

拿上面的数据来看

```py
cities = ["A","B","C","D"]
city_id = {"A":0,"B":1,"C":2,"D":3}
```

读的时候用 `city_id["B"]` 得到1，写回去的时候用 `cities[1]` 就能拿到B。

```py
edges.append((cost,city_id[a],city_id[b]))
```

这里把cost放到最前面，后面直接 `edges.sort()` 就可以按成本从小到大排序了。记得先把cost转成int，不然"10"会排到"2"前面。

## Kruskal

排完序看一下

```py
[(1,1,2), (2,0,2), (3,2,3), (4,0,1), (5,1,3)]
```

上面这个例子刚好取前三条就可以了，那把A到B的成本从4改成1呢？

这时候最便宜的三条边是AB、BC、AC，三个点连成了一个圈，D还在外面。所以每次加边之前得先判断这两个点之前有没有连起来。

### 并查集

```py
fa = list(range(n))

def find(x):
    while fa[x]!=x:
        fa[x] = fa[fa[x]]
        x = fa[x]
    return x
```

刚开始每个点的父节点都是自己。比如加了AB和BC以后，fa就是 `[1,2,2,3]`，从A开始找，先找到B再找到C。中间的 `fa[x] = fa[fa[x]]` 顺便把A的父节点改成C，下次就少找一次。

```py
for cost,a,b in edges:
    x,y = find(a),find(b)
    if x == y:
        continue
    fa[x] = y
    res.append((a,b,cost))
    total += cost
    if len(res) == n-1:
        break
```

这样再碰到AC的时候，两个点找到的根都是C，直接跳过。接下来选CD，花费就是1+1+3=5。

最后看一下res的长度，遍历完所有的边还凑不够n-1条就说明图不连通。只有一个地点的时候不用铺，成本为0。

## 自动生成测试数据

一开始如果直接随机选两个点，有可能生成了一堆边，还有某个点一次都没选到。

```py
edges = [(rand.randrange(i),i) for i in range(1,n)]
used = set(edges)
```

从地点1开始，每次往前随机找一个点连起来。这样先有了n-1条边，剩下的再随机补到m条。

为了防止AB和BA都被加进去，统一把编号小的放前面，用set判重。要生成的边超过所有可能的边的一半时，直接列出剩下的边用 `sample` 抽，不然最后缺一条边的时候可能要随机好多次。

## 测试

在lesson-7目录下运行，沿用上次的argparse。默认读写input.txt和output.txt，也可以自己指定文件名。加上 `-g` 只生成数据，会覆盖指定的输入文件，所以这里另外用test.txt。

```bash
-> % python3 main.py -g 4 5 --seed 7 test.txt
生成测试数据： test.txt
-> % cat test.txt
4 5
地点0 地点1 地点2 地点3
地点0 地点1 10
地点0 地点2 69
地点1 地点3 13
地点2 地点3 47
地点0 地点3 75
-> % python3 main.py test.txt result.txt
总成本： 70
输出文件： result.txt
-> % cat result.txt
最优铺设方案：
地点0 地点1 10
地点1 地点3 13
地点2 地点3 47
总成本：70
```

固定seed方便重复测试。这里地点0可以经过地点1、地点3到地点2，三条边加起来10+13+47=70。

再试一下1000个地点，3000条边

```bash
-> % python3 main.py -g 1000 3000 --seed 7 test.txt
生成测试数据： test.txt
-> % python3 main.py test.txt result.txt
总成本： 19990
输出文件： result.txt
-> % wc -l result.txt
1001 result.txt
```

去掉第一行和最后一行刚好是999条边。测试环境是Python 3.14.7，另外临时用Prim对照了160组自动生成的数据，总成本都一致。

### 图不连通的情况

生成程序会保证连通，所以这里手动写一个，单独把C留出来

```txt
3 1
A B C
A B 1
```

输出

```txt
无法连接所有地点
```
