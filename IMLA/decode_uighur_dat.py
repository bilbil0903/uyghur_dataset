#!/usr/bin/env python3
"""
Uighursoft IMLA UIGHUR.DAT 解码器
解码算法: XOR 0x10 + UTF-16LE
"""


def decode_dat(dat_file, output_file=None):
    """
    解码 UIGHUR.DAT 文件

    Args:
        dat_file: 输入的 .dat 文件路径
        output_file: 输出的 .txt 文件路径 (可选)

    Returns:
        解码后的文本
    """
    with open(dat_file, "rb") as f:
        data = f.read()

    # 从头部读取数据偏移量
    data_offset = int.from_bytes(data[28:32], "little")
    print(f"数据区域偏移量: {data_offset}")

    # 读取数据区域
    data_section = data[data_offset:]

    # XOR 解码 + UTF-16LE 解码
    key = 0x10
    decoded_bytes = bytes([b ^ key for b in data_section])
    text = decoded_bytes.decode("utf-16le", errors="ignore")

    # 保存到文件
    if output_file:
        with open(output_file, "w", encoding="utf-16le") as f:
            f.write(text)
        print(f"解码后的文本已保存到: {output_file}")

    return text


def analyze_dat(dat_file):
    """分析 DAT 文件结构"""
    with open(dat_file, "rb") as f:
        data = f.read()

    print("=" * 50)
    print("UIGHUR.DAT 文件分析")
    print("=" * 50)

    # 文件信息
    print(f"\n文件大小: {len(data)} 字节")

    # 头部信息
    print(f"\n头部信息:")
    print(f"  魔术字符串: {data[:16]}")
    print(f"  数据偏移量: {int.from_bytes(data[28:32], 'little')}")
    print(f"  数据块数量: {int.from_bytes(data[32:36], 'little')}")

    # 数据区域信息
    data_offset = int.from_bytes(data[28:32], "little")
    data_section = data[data_offset:]
    print(f"\n数据区域:")
    print(f"  大小: {len(data_section)} 字节")
    print(f"  解码密钥: 0x10")
    print(f"  解码方式: XOR 0x10 后 UTF-16LE 解码")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("用法: python decode_uighur_dat.py <dat文件> [输出文件]")
        sys.exit(1)

    dat_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    # 分析文件
    analyze_dat(dat_file)

    # 解码
    print("\n正在解码...")
    text = decode_dat(dat_file, output_file)
    print(f"解码完成! 文本长度: {len(text)} 字符")
