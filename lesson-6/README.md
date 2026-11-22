# wtar

> 基于哈夫曼编码的压缩解压程序

## 简介

一个基于哈夫曼编码的压缩解压程序，没啥了

## 功能

- [x] 文件压缩
- [x] 文件解压

## 环境要求

#### Python环境
- Python >= 3.10

#### apt安装
- Debian 13 (trixie)

## 安装

#### Python脚本

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 main.py --help
```

#### ⭐️⭐️apt安装（推荐推荐推荐）

```bash
sudo install -d -m 755 /etc/apt/keyrings
curl -fsSL https://source.chihiro.host/chihiro-archive-key.asc \
  | sudo gpg --dearmor \
  -o /etc/apt/keyrings/chihiro-archive-keyring.gpg
sudo chmod 644 /etc/apt/keyrings/chihiro-archive-keyring.gpg
echo "deb [arch=amd64 signed-by=/etc/apt/keyrings/chihiro-archive-keyring.gpg] https://source.chihiro.host stable main" \
  | sudo tee /etc/apt/sources.list.d/chihiro.list

sudo apt update 
sudo apt install wtar
wtar --help
```

> 实现方式参考NOTE.md后半部分，不太难..😵‍💫


## 使用
```bash
-> % wtar --help
usage: wtar [-h] (-c | -d) input output

基于哈夫曼编码的文件压缩工具

positional arguments:
  input             输入文件路径
  output            输出文件路径

options:
  -h, --help        show this help message and exit
  -c, --compress    压缩文件
  -d, --decompress  解压文件
```

压缩文件

```bash
wtar -c input.file output.wtar
```

解压文件

```bash
wtar -d input.wtar output.file
```

## 写在最后

这是第一次尝试性做自己的apt源，有不准的地方欢迎提交issue