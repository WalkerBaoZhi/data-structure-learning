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
