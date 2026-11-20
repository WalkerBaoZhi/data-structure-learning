import argparse
import heapq
import struct

class Node:
    def __init__(self,num,byte=None):
        self.num = num
        self.byte = byte
        self.left = None
        self.right = None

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
    return fre,ori_size

# def test_fre(file_name):
#     fre = read_file(file_name)
#     for i in range(256):
#         if fre[i]!=0:
#             print(f"{i} : {fre[i]}")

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

def gen_path(root):
    paths = {}
    def dfs(node,path):
        if node is None:
            return
        if node.byte is not None:
            paths[node.byte] = path
            return
        dfs(node.left,path+"0")
        dfs(node.right,path+"1")
    if root is None:
        return paths
    if root.byte is not None:
        paths[root.byte] = "0"
    else:
        dfs(root,"")
    return paths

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




# 压缩部分
def write_header(f, ori_size, tree_data):
    f.write(struct.pack(">4sQI", b"wtar", ori_size, len(tree_data)))
    f.write(tree_data)

# 压缩函数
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







# 解压部分
# 读取文件头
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
        # read_file(args.input)
        compress_file(args.input,args.output)
        # print(read_file(args.input))
        # test_fre(args.input)


    elif args.decompress:
        print("执行解压")
        print("输入文件：", args.input)
        print("输出文件：", args.output)
        decompress_file(args.input,args.output)



if __name__ == "__main__":
    main()
