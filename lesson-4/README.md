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

## 技术栈

### 文件的读取

看给了一个巨大巨大的txt，一次性读入肯定爆炸，使用流式读入

```py
from collections import defaultdict

def run(infile, outfile):
    d = defaultdict(int)
    with open(infile,'r',encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if not line: continue
            t = token_en(line) if is_en(line) else token_cn(line)
            if len(t)<2: continue
            for i in range(len(t)-1):
                d[(t[i],t[i+1])] += 1

    with open(outfile,'w',encoding='utf-8') as g:
        for (a,b),c in d.items():
            g.write(a+" "+b+" "+str(c)+"\n")
```

> 当然这个代码是从第二节课的东西搬过来的(doge

改进一下

```diff
from collections import defaultdict

def run(infile, outfile):
    d = defaultdict(int)
    with open(infile,'r',encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if not line: continue
-           t = token_en(line) if is_en(line) else token_cn(line)
+           t = token_cn(line)
            if len(t)<2: continue
            for i in range(len(t)-1):
                d[(t[i],t[i+1])] += 1

    with open(outfile,'w',encoding='utf-8') as g:
        for (a,b),c in d.items():
            g.write(a+" "+b+" "+str(c)+"\n")
```

### 文件的切分

```py
def token_cn(s):
    return list(s.strip())
```

经过以上两个步骤，文本就变成了可以处理的格式

```text
我 是 奶 龙
```

### 建立字典并且写入json ⭐️

**这个是重中之重**

> [!TIP]
> 注意json保存时不能用元组直接保存

```py
from collections import defaultdict
import json

