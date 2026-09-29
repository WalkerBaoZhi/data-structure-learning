# 第四次作业

## 大致的实现思路

理解了一下，大概就是读入一个文件，然后构建一个json存档作为一个记录，最后生成的时候直接通过前两个字来预测

```py
table = {
    ("山", "静"): {"水": 1, "，": 1, "风": 1}
}
```

我们可以把这个东西存成一个json

```json
table = {
    "山": {
        "静": {"水": 1, "，": 1, "风": 1}
    },
    "水": {
        "流": {"，": 1, "山": 2, "。": 1}
    }
}
```

然后去读取

## TODO

- [x] 基本框架
- [x] 学习部分
- [ ] 生成部分
- [ ] 命令行调起部分

## 技术栈

### 文件的读取和切分

看给了一个巨大巨大的txt，一次性读入肯定爆炸，使用流式读入，代码跟`lesson-2`一样

```py
# 读入训练文件
    with open(infile,'r',encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if not line: continue
            t = list(line)
```

### 建立字典并且写入json ⭐️

**这个是重中之重**

> [!TIP]
> 注意json保存时不能用元组直接保存

```py
# 建立一个字典
    d = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))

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
```

到这里，学习的部分就结束了，下面开始生成部分

---

