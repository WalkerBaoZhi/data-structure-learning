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
- [x] 生成部分
- [x] 命令行调起部分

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

> 累死了


### 字符串的生成

先使用 `get_start_word` 函数搞出来开头两个字，因为我做的 `--start` 是个可选参数，所以要考虑到用户可能收入0 1 2个汉字，必须保证 `generate` 函数得到的开头是两个字

```py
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
```

然后使用 `generate` 函数生成字符串

```py
def generate(table,start,max_length,seed):
    random.seed(seed)
    w1,w2,res = get_start_word(table,start)
    # 下面需要append需要把res转为list
    res_ch = list(res)
    while len(res_ch)<=max_length:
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
```

这个地方的按权重生成下一个字 `gen_char = random.choices(ch,weights=weight,k=1)[0]`

### 命令行读取

可以用 `sys.argv` 的，但是考虑到灵活性，选择了 `argparse` 

```py
import argprase

parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command")
    # 解析学习命令
    # python3 main.py learn input.file --output xxx.xxx (default is data.json)
    tui_learn = sub.add_parser("learn")
    tui_learn.add_argument("input")
    tui_learn.add_argument("--output",default="data.json")

    # 生成
    # python3 main.py generate --use xxx.file --start "你好" --length 200 --seed 100
    tui_gen = sub.add_parser("generate")
    tui_gen.add_argument("--use",default="data.json")
    tui_gen.add_argument("--start",default=None) # 默认从没有开头开始
    tui_gen.add_argument("--length",type=int,default=50) # max gen lehgth
    tui_gen.add_argument("--seed",type=int,default=None) # seed for random

    args = parser.parse_args()

    if args.command == "learn":
        # 如果学习扒拉扒拉的代码
        read(args.input,args.output)

        
    elif args.command == "generate":
        # 如果生成扒拉扒拉的代码
        data = open_json(args.use)
        print(generate(data,args.start,args.length,args.seed))
    else:
        print("参数过少")
```

## 开始入门

### 学习

```bash
python3 mian.py learn {your learning file}
```

## 生成

```bash
python3 main.py generate
# 可选参数
--use 你的数据集，默认data.json
--start 开始的词
--length 最大长度，默认50
--seed 随机种子，默认无
```

## 示例

```bash
# 学习
python3 main.py learn /mnt/d/learn.in

# 生成
python3 main.py generate --use data.json --start 你的 --length 100 --seed 212
```
输出

```text
你的政党为了“一九七五年计划的一项公用事业。到目前我国的地区已呈腐朽，先有“不可能巩固亚洲的未决的难侨和印度当作一般只有这哀痛压倒西风压倒西德、马·马卢姆·达斯省的图画了一项技术。空气，大破中国举办了，
```

## 附加

按词生成也很简单，只需要引入 `jieba` 库即可

```diff
+++ word.json

+ import jieba

- t = list(line)
+ word = jieba.lcut(line)
+ t = list(word)
```

快速开始

```bash
pip install jieba
python3 word.py learn learn.in --output word.json
python3 word.py generate --length 50
```

保存的json

```json
{
  "【": {
    "北京": {
      "讯": 837,
      "分社": 2,
      "迅": 1,
      "新华社": 1,
      "新华": 4,
      "二十九日": 1,
      "读者": 1
    },
    "新华社": {
      "北京": 3141,
      "西南": 65,
      "汉口": 525,
      "布拉格": 922,
      "沈阳": 874,
      "上海": 955,
      "南京": 361,
      "平壤": 1458,
      "华南": 74,
      "桂林": 13,
      "重庆": 375,
      "西安": 398,
      "】": 136,
      "兰州": 76,
      "大连": 71,
      "归绥": 44,
      "二十五日": 636,
      "迪化": 88,
      ...
```

输出的结果

```text
侯德原发明八八式高射炮。他们计划再买”“陆军展开了热烈的欢迎。在民主革命时期阶级斗争的活；这会使国际协定的全文，全文如下：尊敬的朋友遍天下。”（同上）野兽：
```