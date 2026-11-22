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

接下来我打算把它打包成一个deb程序并且部署到我的源上面

| 环节 | 工具 | 用途 |
|---|---|---|
| Python 打包 | PyInstaller | 生成独立可执行文件 |
| Debian 包制作 | dpkg-deb | 制作 .deb |
| 软件源管理 | aptly | 管理版本、生成软件仓库 |
| 仓库签名 | GPG | 让 apt 验证软件源可信性 |
| 网站服务 | Nginx | 通过 HTTPS 提供软件源 |

## 构建可执行二进制

```bash
# 安装pyinstaller
pip install --upgrade pyinstaller

# 生成二进制
python -m PyInstaller \
    --clean \
    --noconfirm \
    --onefile \
    --name wtar \
    main.py
```

**但是考虑到我的系统是Debian 13，但是用Ubuntu的人会多一些（至少我见到的是这样）所以还得构建兼容Ubuntu 22.04+的系统

```dockerfile
FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

# 安装 Python 和构建工具
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    binutils \
    && rm -rf /var/lib/apt/lists/*

# 创建独立 Python 环境
RUN python3 -m venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

# 安装 PyInstaller
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir pyinstaller

WORKDIR /app

CMD ["pyinstaller", \
     "--clean", \
     "--noconfirm", \
     "--onefile", \
     "--name", "wtar", \
     "main.py"]
```

构建镜像
```bash
docker build -t wtar-builder .
```

## 创建.deb软件包

先说一下.deb的格式（本质压缩包..）

```
pkg
├── DEBIAN
│   └── control
└── usr
    └── bin
        └── 程序
```

编写control文件
```bash
vim pkg/DEBIAN/control
```
插入
```
Package: wtar
Version: 1.0.0-1
Section: utils
Priority: optional
Architecture: amd64
Maintainer: Walker BaoZhi
Depends: libc6 (>= 2.35), zlib1g
Description: Huffman-based file compression utility
 A command-line file compression utility implemented
 in Python using the Huffman coding algorithm.
```

> 都能看懂

构建 `.deb` 文件

```bash
dpkg-deb --build --root-owner-group \
    pkg \
    packages/wtar_1.0.0-1_amd64.deb
```

检查一下
```bash
dpkg-deb -I packages/wtar_1.0.0-1_amd64.deb
dpkg-deb -c packages/wtar_1.0.0-1_amd64.deb
```

> -I 查看元数据 -c 查看内部文件

至此本地就结束了，现在可以
```bash
sudo apt install ./packages/wtar_1.0.0-1_amd64.deb
```

## 部署云端软件源

我这有环境docker+nginx+npm，现在只需要走这个流程就行

```
用户的 apt
    │
    │ HTTPS
    ▼
source.chihiro.host
    │
    ▼
NPM（负责 HTTPS 证书、域名和反代）（有手就行）
    │
    │ HTTP（Docker 内部网络）
    ▼
wtar-repo:80
    │
    ▼
APT 仓库文件
```

在服务器建立仓库
```
my-repo/
├── incoming  暂存文件
└── public  发布
```

生成密钥
```bash
gpg --full-generate-key
```
按照提示做

> 我们需要生成大量的随机字节。在质数生成期间做些其他操作（敲打键盘、移动鼠标、读写硬盘之类的）将会是一个不错的主意；这会让随机数发生器有更好的机会获得足够的熵。
> 666

导出公钥
```bash
mkdir -p /opt/my-repo/keys
chmod 700 /opt/my-repo/keys

gpg --armor --export "Chihiro APT Repository" \
    > /opt/my-repo/keys/chihiro-archive-key.asc
```

使用docker构建我们的aptly仓库

```Dockerfile
FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive

# 使用阿里云 Debian 镜像源（清华源在本网络返回 403，不可用）
RUN rm -f /etc/apt/sources.list.d/debian.sources && \
    cat > /etc/apt/sources.list <<'SOURCES'
deb http://mirrors.aliyun.com/debian/ bookworm main contrib non-free non-free-firmware
deb http://mirrors.aliyun.com/debian/ bookworm-updates main contrib non-free non-free-firmware
deb http://mirrors.aliyun.com/debian/ bookworm-backports main contrib non-free non-free-firmware
deb http://mirrors.aliyun.com/debian-security bookworm-security main contrib non-free non-free-firmware
SOURCES

# 强制使用 IPv4
RUN echo 'Acquire::ForceIPv4 "true";' > /etc/apt/apt.conf.d/99force-ipv4

# 安装 aptly、GPG 和证书
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        aptly \
        gnupg \
        ca-certificates && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /work

CMD ["aptly", "version"]
```

```bash
docker build -t aptly:local .
```

验证一下
```bash
docker run --rm aptly:local
```

理论上输出版本信息

继续把我们的APT专用密钥从 `~/.gnupg` 中分离出来，因为过会儿要把目录挂载给docker

```bash
install -d -m 700 /opt/my-repo/gnupg

set -o pipefail

gpg --export-secret-keys --armor 主密钥长KEY ID | \
gpg --homedir /opt/my-repo/gnupg --import
```

创建aptly的数据仓库

```bash
mkdir -p /opt/my-repo/data
```

创建aptly本地仓库

```bash
docker run --rm \
  -v /opt/my-repo/data:/root/.aptly \
  -v /opt/my-repo/gnupg:/root/.gnupg \
  aptly:local \
  aptly repo create \
    -distribution=stable \
    -component=main \
    wtar
```

把wtar加入仓库

```bash
docker run --rm \
  -v /opt/my-repo/data:/root/.aptly \
  -v /opt/my-repo/incoming:/incoming:ro \
  aptly:local \
  aptly repo add wtar /incoming/wtar_1.0.0-1_amd64.deb
```

创建文件使得容器能够得到 `Chihiro APT Repo` 的密码

```bash
install -m 600 /dev/null /opt/my-repo/gnupg/passphrase
```

**发布软件源**

```bash
docker run --rm \
  -v /opt/my-repo/data:/root/.aptly \
  -v /opt/my-repo/gnupg:/root/.gnupg \
  aptly:local \
  aptly publish repo \
    -batch \
    -architectures=amd64 \
    -gpg-key=F28C86B4807F5C48 \
    -gpg-provider=gpg \
    -passphrase-file=/root/.gnupg/passphrase \
    -distribution=stable \
    -component=main \
    wtar
```

配置npm反代（有手就行）

## 在本地安装

下载安装仓库密钥

```bash
sudo install -d -m 755 /etc/apt/keyrings
curl -fsSL https://source.chihiro.host/chihiro-archive-key.asc \
  | sudo gpg --dearmor \
  -o /etc/apt/keyrings/chihiro-archive-keyring.gpg
sudo chmod 644 /etc/apt/keyrings/chihiro-archive-keyring.gpg
```

添加软件源

```bash
echo "deb [arch=amd64 signed-by=/etc/apt/keyrings/chihiro-archive-keyring.gpg] https://source.chihiro.host stable main" \
  | sudo tee /etc/apt/sources.list.d/chihiro.list
```

更新软件源 `sudo apt update`

预期输出
```
获取:4 https://source.chihiro.host stable InRelease [4,306 B]
获取:8 https://source.chihiro.host stable/main amd64 Packages [509 B]
```

## 安装wtar

```bash
sudo apt install wtar
wtar --help
```