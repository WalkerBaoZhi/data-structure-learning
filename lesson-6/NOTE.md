# 第六次作业

## 构建命令行读取

```py
import argparse

def main():
    parser = argparse.ArgumentParser(
        description="基于哈夫曼编码的文件压缩工具"
    )

    group = parser.add_mutually_exclusive_group(required=True)

    group.add_argument(
        "-c", "--compress",
        action="store_true",
        help="压缩文件"
    )

    group.add_argument(
        "-d", "--decompress",
        action="store_true",
        help="解压文件"
    )

    parser.add_argument("input", help="输入文件路径")
    parser.add_argument("output", help="输出文件路径")

    args = parser.parse_args()

    if args.compress:
        print("执行压缩")
        print("输入文件：", args.input)
        print("输出文件：", args.output)

    elif args.decompress:
        print("执行解压")
        print("输入文件：", args.input)
        print("输出文件：", args.output)

```

```bash
-> % python3 main.py -h
usage: main.py [-h] (-c | -d) input output

基于哈夫曼编码的文件压缩工具

positional arguments:
  input             输入文件路径
  output            输出文件路径

options:
  -h, --help        show this help message and exit
  -c, --compress    压缩文件
  -d, --decompress  解压文件
```

## 设计读取部分

采用 `rb` 读入，哈夫曼压缩本质上就是对二进制的文本处理，加上b就是二进制读入，每次读入4096byte的data防止爆炸

```py
def read_file(file_name):
    fre = [0] * 256
    ori_size = 0
    with open(file_name,"rb") as f:
        while True:
            data = f.read(4096)
            if not data:
                break
            ori_size+=len(data)
            for byte in data:
                fre[byte]+=1
    return fre

def test_fre(file_name):
    fre = read_file(file_name)
    for i in range(256):
        if fre[i]!=0:
            print(f"{i} : {fre[i]}")
```

in
```
AAABBCC
```

out
```
65 : 3
66 : 2
67 : 2
```

## 设计哈夫曼树


使用最小堆来对之前得到的 `fre` 排序，之后依次遍历，找出最小的两坨合并成一个新的节点

```py
def build_tree(fre):
    heap=[]
    sorial=0
    for i in range(256):
        if fre[i]>0:
            node=Node(fre[i],i)
            heapq.heappush(heap,(node.num,sorial,node))
            sorial+=1
    if len(heap) == 0:
        return None
    while len(heap)>1:
        # 最小的两个节点
        num1,_,node1 = heapq.heappop(heap)
        num2,_,node2 = heapq.heappop(heap)
        # 添加父节点
        up_node = Node(num1+num2)
        up_node.left = node1
        up_node.right = node2
        # 建立父节点
        heapq.heappush(heap,(up_node.num,sorial,up_node))
        sorial+=1
    return heap[0][2]
```

## 构建压缩文件

<div class="Box-JYjgF4" data-d-component="box" data-d-direction="col" data-d-has-border="" style="border: 1px solid var(--color-border); border-radius: var(--dil-radius-lg); --w-box-gutter-block-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-block-start: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-start: calc(var(--spacing, 0.25rem) * 3); padding-block: calc(var(--spacing, 0.25rem) * 3); padding-inline: calc(var(--spacing, 0.25rem) * 3); gap: calc(var(--spacing, 0.25rem) * 2);"><h2 class="TextBase-kDAqPL Title-ij922C" data-d-text-flow="" data-d-component="title" data-d-size="lg" data-d-weight="semibold"><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(237, 237, 237);"><strong class="Emphasis-BHzYtQ">war 文件格式</strong></span></h2><div class="Box-JYjgF4" data-d-component="box" data-d-direction="col" data-theme="dark" style="--smoothing-background-color: #2563EB; border-radius: var(--dil-radius-md); --w-box-gutter-block-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-block-start: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-start: calc(var(--spacing, 0.25rem) * 3); padding-block: calc(var(--spacing, 0.25rem) * 3); padding-inline: calc(var(--spacing, 0.25rem) * 3); background-color: rgb(37, 99, 235); gap: calc(var(--spacing, 0.25rem) * 1);"><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text"><span class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-default-strong="" data-d-inline=""><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(237, 237, 237);"><strong class="Emphasis-BHzYtQ">Magic：4 字节</strong></span></span></p><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-size="xs" style="color: rgb(219, 234, 254);"><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(219, 234, 254);">固定为 WAR，用于识别压缩文件</span></p></div><div class="Box-JYjgF4" data-d-component="box" data-d-direction="col" data-theme="dark" style="--smoothing-background-color: #0D9488; border-radius: var(--dil-radius-md); --w-box-gutter-block-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-block-start: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-start: calc(var(--spacing, 0.25rem) * 3); padding-block: calc(var(--spacing, 0.25rem) * 3); padding-inline: calc(var(--spacing, 0.25rem) * 3); background-color: rgb(13, 148, 136); gap: calc(var(--spacing, 0.25rem) * 1);"><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text"><span class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-default-strong="" data-d-inline=""><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(237, 237, 237);"><strong class="Emphasis-BHzYtQ">原文件大小：8 字节</strong></span></span></p><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-size="xs" style="color: rgb(204, 251, 241);"><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(204, 251, 241);">记录原文件有多少个字节</span></p></div><div class="Box-JYjgF4" data-d-component="box" data-d-direction="col" data-theme="dark" style="--smoothing-background-color: #7C3AED; border-radius: var(--dil-radius-md); --w-box-gutter-block-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-block-start: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-start: calc(var(--spacing, 0.25rem) * 3); padding-block: calc(var(--spacing, 0.25rem) * 3); padding-inline: calc(var(--spacing, 0.25rem) * 3); background-color: rgb(124, 58, 237); gap: calc(var(--spacing, 0.25rem) * 1);"><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text"><span class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-default-strong="" data-d-inline=""><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(237, 237, 237);"><strong class="Emphasis-BHzYtQ">频率表：2048 字节</strong></span></span></p><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-size="xs" style="color: rgb(237, 233, 254);" data-thread-reading-passage=""><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(237, 233, 254);">256 种字节，每种使用 8 字节记录出现次数</span></p></div><div class="Box-JYjgF4" data-d-component="box" data-d-direction="col" data-theme="dark" style="--smoothing-background-color: #64748B; border-radius: var(--dil-radius-md); --w-box-gutter-block-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-block-start: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-end: calc(var(--spacing, 0.25rem) * 3); --w-box-gutter-inline-start: calc(var(--spacing, 0.25rem) * 3); padding-block: calc(var(--spacing, 0.25rem) * 3); padding-inline: calc(var(--spacing, 0.25rem) * 3); background-color: rgb(100, 116, 139); gap: calc(var(--spacing, 0.25rem) * 1);"><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text"><span class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-default-strong="" data-d-inline=""><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(237, 237, 237);"><strong class="Emphasis-BHzYtQ">编码数据：不定长</strong></span></span></p><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-size="xs" style="color: rgb(241, 245, 249);"><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(241, 245, 249);">真正压缩后的二进制数据</span></p></div><div class="Divider-aIXBUs" data-d-component="divider" style="--divider-color: var(--color-border-subtle); --divider-size: 1px;"></div><div class="Box-JYjgF4" data-d-auto-spacing="" data-d-component="row" data-d-direction="row" data-d-justify="between"><p class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text"><span class="TextBase-kDAqPL Text-dOmvsS" data-d-text-flow="" data-d-component="text" data-d-default-strong="" data-d-inline=""><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(237, 237, 237);"><strong class="Emphasis-BHzYtQ">固定文件头大小</strong></span></span></p><h1 class="TextBase-kDAqPL Title-ij922C" data-d-text-flow="" data-d-component="title" data-d-size="xl" data-d-weight="semibold" data-d-tabular-nums="true" style="color: var(--color-text-success);"><span data-d-stream-run="" data-d-text-flow="run" style="--d-stream-ink: rgb(4, 184, 76);"><strong class="Emphasis-BHzYtQ">2060 B</strong></span></h1></div></div>

<!-- 这是复制的hhh -->

### 把一颗树变成一段数据

```py
def save_tree(root):
    data = bytearray()

    def dfs(node):
        if node is None:
            return

        if node.byte is not None:
            data.append(1)
            data.append(node.byte)
        else:
            data.append(0)
            dfs(node.left)
            dfs(node.right)

    if root is not None:
        dfs(root)

    return data
```

### 相对应的解码

```py
def load_tree(data):
    index = 0

    def dfs():
        nonlocal index

        flag = data[index]
        index += 1

        if flag == 1:
            byte = data[index]
            index += 1
            return Node(0, byte)

        if flag == 0:
            node = Node(0)
            node.left = dfs()
            node.right = dfs()
            return node

        raise ValueError("无效的哈夫曼树数据")

    if len(data) == 0:
        return None

    root = dfs()

    if index != len(data):
        raise ValueError("哈夫曼树数据存在多余内容")

    return root
```

### 写入文件头

```py
import struct

def write_header(f, ori_size, tree_data):
    f.write(struct.pack(">4sQI", b"WTAR", ori_size, len(tree_data)))
    f.write(tree_data)
```

### 完善压缩函数

```py
def compress_file(in_file,out_file):
    # 1. 读取原文件，统计频率和原文件大小
    fre,ori_size = read_file(in_file)
    # 2. 构建哈夫曼树
    root = build_tree(fre)
    # 3. 生成哈夫曼编码表
    paths = gen_path(root)
    # 4. 序列化哈夫曼树
    tree_data = save_tree(root)
    # 5. 打开输出文件，写入文件头
    with open(out_file,"wb") as f:
        write_header(f,ori_size,tree_data)
        # 空文件不需要继续压缩
        if ori_size == 0:
            return
    # 6 再次读取源文件，逐字节编码
        buffer = 0
        count = 0

        with open(in_file,"rb") as src:
            while True:
                data = src.read(4096)

                if not data:
                    break

                for byte in data:
                    code = paths[byte]

                    for bit in code:
                        buffer = (buffer << 1) | int(bit)
                        count += 1

                        # 凑够8位，写入一个字节
                        if count == 8:
                            f.write(bytes([buffer]))
                            buffer = 0
                            count = 0

        # 7. 处理最后不足8位的数据
        if count > 0:
            buffer = buffer << (8 - count)
            f.write(bytes([buffer]))
```

## 测试压缩文件

至此，我们的wtar文件已经构建完毕，尝试压缩

```bash
echo 'hello hello hello' > test.in
python3 main.py -c test.in test.wtar
```

查看文件

```bash
xxd test.in
```
```
00000000: 6865 6c6c 6f20 6865 6c6c 6f20 6865 6c6c  hello hello hell
00000010: 6f0a
```

```bash
xxd test.wtar
```
```
00000000: 7774 6172 0000 0000 0000 0012 0000 0011  wtar............
00000010: 0000 016f 0001 0a01 2000 016c 0001 6501  ...o.... ..l..e.
00000020: 68fa 87f5 0fea 10                        h......
```

## 解压部分

### 读取文件头

检查文件头是不是wtar

```
def read_header(f):
    header = f.read(16)

    if len(header) != 16:
        raise ValueError("文件头不完整")

    magic,ori_size,tree_len = struct.unpack(">4sQI",header)

    if magic != b"wtar":
        raise ValueError("不是有效的 wtar 文件")

    # 读取哈夫曼树
    tree_data = f.read(tree_len)

    if len(tree_data) != tree_len:
        raise ValueError("哈夫曼树数据不完整")

    return ori_size,tree_data
```

### 解压文件
```py
def decompress_file(in_file,out_file):
    with open(in_file,"rb") as f:
        # 1. 读取文件头
        ori_size,tree_data = read_header(f)
        # 2. 还原哈夫曼树
        root = load_tree(tree_data)
        # 3. 打开输出文件
        with open(out_file,"wb") as out:
            # 4. 空文件处理
            if ori_size == 0:
                return
            if root is None:
                raise ValueError("哈夫曼树不存在")
            # 只有一种字节的特殊情况
            if root.byte is not None:
                out.write(bytes([root.byte]) * ori_size)
                return
            # 5. 读取压缩数据并解码
            current = root
            decoded = 0
            while decoded < ori_size:
                data = f.read(4096)
                if not data:
                    raise ValueError("压缩数据不完整")
                for byte in data:
                    for i in range(7,-1,-1):
                        bit = (byte >> i) & 1
                        if bit == 0:
                            current = current.left
                        else:
                            current = current.right
                        if current is None:
                            raise ValueError("无效的哈夫曼编码")
                        # 到达叶子节点
                        if current.byte is not None:
                            out.write(bytes([current.byte]))
                            decoded += 1
                            current = root
                            if decoded == ori_size:
                                break
                    if decoded == ori_size:
                        break
```

## 测试

让AI写了个测试脚本 `test.sh`
测试以下几种文件

- 普通文本
- 空文件
- 单一字节AAAAAA
- 全部256字节
- 二进制文件

均通过压缩

## 结束了吗？

**肯定没有**