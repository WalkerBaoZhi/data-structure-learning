
#!/bin/bash

# 测试脚本
# 使用方法：bash test.sh

set -e

# 获取当前脚本所在目录
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
TEST_DIR="$BASE_DIR/test"
PROGRAM="$BASE_DIR/main.py"

# 创建测试目录
mkdir -p "$TEST_DIR"

echo "================================"
echo "       哈夫曼压缩程序测试"
echo "================================"

# 检查程序是否存在
if [ ! -f "$PROGRAM" ]; then
    echo "[错误] 找不到 main.py"
    exit 1
fi

# 清理之前的测试文件
rm -f "$TEST_DIR"/*

# 测试1：普通文本
echo
echo "[测试1] 普通文本"

echo "hello hello hello" > "$TEST_DIR/test1.in"

python3 "$PROGRAM" -c "$TEST_DIR/test1.in" "$TEST_DIR/test1.wtar"
python3 "$PROGRAM" -d "$TEST_DIR/test1.wtar" "$TEST_DIR/test1.out"

if cmp -s "$TEST_DIR/test1.in" "$TEST_DIR/test1.out"; then
    echo "[通过] 普通文本测试"
else
    echo "[失败] 普通文本测试"
    exit 1
fi

# 测试2：空文件
echo
echo "[测试2] 空文件"

touch "$TEST_DIR/test2.in"

python3 "$PROGRAM" -c "$TEST_DIR/test2.in" "$TEST_DIR/test2.wtar"
python3 "$PROGRAM" -d "$TEST_DIR/test2.wtar" "$TEST_DIR/test2.out"

if cmp -s "$TEST_DIR/test2.in" "$TEST_DIR/test2.out"; then
    echo "[通过] 空文件测试"
else
    echo "[失败] 空文件测试"
    exit 1
fi

# 测试3：只有一种字节
echo
echo "[测试3] 单一字节"

python3 -c "open('$TEST_DIR/test3.in','wb').write(b'A' * 10000)"

python3 "$PROGRAM" -c "$TEST_DIR/test3.in" "$TEST_DIR/test3.wtar"
python3 "$PROGRAM" -d "$TEST_DIR/test3.wtar" "$TEST_DIR/test3.out"

if cmp -s "$TEST_DIR/test3.in" "$TEST_DIR/test3.out"; then
    echo "[通过] 单一字节测试"
else
    echo "[失败] 单一字节测试"
    exit 1
fi

# 测试4：包含全部256种字节
echo
echo "[测试4] 全部256种字节"

python3 -c "open('$TEST_DIR/test4.in','wb').write(bytes(range(256)) * 100)"

python3 "$PROGRAM" -c "$TEST_DIR/test4.in" "$TEST_DIR/test4.wtar"
python3 "$PROGRAM" -d "$TEST_DIR/test4.wtar" "$TEST_DIR/test4.out"

if cmp -s "$TEST_DIR/test4.in" "$TEST_DIR/test4.out"; then
    echo "[通过] 全部256种字节测试"
else
    echo "[失败] 全部256种字节测试"
    exit 1
fi

# 测试5：较大的随机文件
echo
echo "[测试5] 随机二进制文件"

dd if=/dev/urandom of="$TEST_DIR/test5.in" bs=1M count=5 status=none

python3 "$PROGRAM" -c "$TEST_DIR/test5.in" "$TEST_DIR/test5.wtar"
python3 "$PROGRAM" -d "$TEST_DIR/test5.wtar" "$TEST_DIR/test5.out"

if cmp -s "$TEST_DIR/test5.in" "$TEST_DIR/test5.out"; then
    echo "[通过] 随机二进制文件测试"
else
    echo "[失败] 随机二进制文件测试"
    exit 1
fi

echo
echo "================================"
echo "          测试全部通过"
echo "================================"

echo
echo "测试文件大小："
du -h "$TEST_DIR"/*.in "$TEST_DIR"/*.wtar
