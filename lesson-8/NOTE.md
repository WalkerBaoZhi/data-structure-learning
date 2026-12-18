# 第八次作业

## 随机生成有向无环图

上次生成测试数据的时候把两个地点的编号排了个序，防止AB和BA重复。那这次直接给它加个方向，从编号小的指向编号大的会怎么样？

```txt
0 -> 1 -> 2 -> 3
```

从0出发，走一步编号就大一点，怎么走都回不到0了。从其他点出发也是一样的，所以这样生成的图肯定没有环。

但是这样有个问题，假如我想生成一条3到1的边呢？

先把这4个点打乱一下

```py
import random

rand = random.Random(7)
a = list(range(4))
rand.shuffle(a)
print(a)
```

```txt
[3, 1, 0, 2]
```

这时候3排在第一个，后面的1、0、2都可以连，1可以连0和2，0只能连2，2就没得连了。

```py
edges = []
for i in range(len(a)):
    for j in range(i+1,len(a)):
        edges.append((a[i],a[j]))
print(edges)
```

```txt
[(3, 1), (3, 0), (3, 2), (1, 0), (1, 2), (0, 2)]
```

这里要注意一下，变大的是下标，a[i]完全可以比a[j]大。

要几条边就从里面抽几条，和上次一样用sample，省得自己判重

```py
print(rand.sample(edges,4))
```

```txt
[(0, 2), (3, 1), (1, 2), (3, 2)]
```

一共n个点，第一个点有n-1条边可以选，第二个有n-2条，往后加起来最多有n*(n-1)/2条边。这次没要求连通，所以一条边都不选也可以。

## 根据工序构造有向无环图

先把题目里面的工序和依赖关系存一下

```py
a = list("ABCDEFGHIJ")
edges = [("A","E"),("A","F"),("B","G"),("B","H"),("C","I"),
         ("C","J"),("E","G"),("E","H"),("G","I"),("G","J")]
```

拿 `<A,E>` 来看，先做完A才能做E，画出来就是 `A -> E`。那A做完了就可以做E和F，E做完了是不是就可以做G和H了？

再往前看一下还有个B，假如B没做完，G和H一个都做不了。所以除了要知道A做完了后面有哪些工序，还得知道每个工序前面有几个没做完的，这个就可以用入度来存。

```py
graph = {i:[] for i in a}
degree = {i:0 for i in a}

for x,y in edges:
    graph[x].append(y)
    degree[y]+=1

for i in a:
    print(i,graph[i],degree[i])
```

```txt
A ['E', 'F'] 0
B ['G', 'H'] 0
C ['I', 'J'] 0
D [] 0
E ['G', 'H'] 1
F [] 1
G ['I', 'J'] 2
H [] 2
I [] 2
J [] 2
```

这里有个D，题目给的10条边里面一次都没出现过，所以一开始就得把所有的工序加进去，不然D就丢了。

### 拓扑排序

现在图是画出来了，怎么知道里面有没有环？

先把入度为0的A、B、C、D放到队列里面。拿出A，把E和F的入度各减1，刚好都变成0了，放到队尾。再拿出B，G和H的入度从2变成1，还得等E。

```py
from collections import deque

def top_sort(graph,degree):
    degree = degree.copy()
    q = deque(i for i in graph if degree[i] == 0)
    res = []
    while q:
        x = q.popleft()
        res.append(x)
        for y in graph[x]:
            degree[y]-=1
            if degree[y] == 0:
                q.append(y)
    return res

res = top_sort(graph,degree)
print(res)
```

```txt
['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
```

刚好按字母顺序排出来了。其实D放哪里都可以，E和F换一下也行，只要每条边的起点都排在终点前面就行了。

### 加一条边试一下

假如现在要求做完I才能做E

```py
graph["I"].append("E")
degree["E"]+=1
res = top_sort(graph,degree)
print(res)
print(len(res) == len(a))
```

```txt
['A', 'B', 'C', 'D', 'F']
False
```

这时候队列已经空了，还有5个工序没做。E要等I，I要等G，G又要等E，绕回来了。

```txt
E -> G -> I
^         |
|_________|
```

H和J也没做，但是它们两个连出边都没有，肯定不在环里面。H在等E，J在等G，也跟着卡住了。

所以最后比较一下res的长度和工序数就知道有没有环了。再看一下第一问，打乱以后得到的那个列表其实就是提前给这个图排好的一种拓扑序。
