#!/usr/bin/env python3
"""
Bilkan 多语言词典解码器
支持汉语→维吾尔语、维吾尔语→汉语、英语→维吾尔语等5个词典
"""

import struct
import os
import sys


class BilkanDecoder:
    def __init__(self, dict_dir):
        self.dict_dir = dict_dir
        self.dictionaries = {
            "chuy": ("chuy.idx", "chuy.dat"),  # 汉语→维吾尔语
            "uych": ("uych.idx", "uych.dat"),  # 维吾尔语→汉语
            "enuy": ("enuy.idx", "enuy.dat"),  # 英语→维吾尔语
            "uyen": ("uyen.idx", "uyen.dat"),  # 维吾尔语→英语
            "uyuy": ("uyuy.idx", "uyuy.dat"),  # 维吾尔语→维吾尔语
        }

    def decode_entry(self, data):
        """解码单条记录 - XOR with first byte then UTF-8"""
        if len(data) == 0:
            return ""
        key = data[0]
        decoded = bytes(b ^ key for b in data)
        return decoded.decode("utf-8", errors="replace")

    def parse_idx_file(self, idx_path):
        """解析索引文件"""
        entries = []
        with open(idx_path, "rb") as f:
            idx_data = f.read()

        pos = 0
        while pos < len(idx_data):
            null_pos = idx_data.find(b"\x00", pos)
            if null_pos == -1:
                break

            keyword = idx_data[pos:null_pos].decode("utf-8", errors="ignore")
            if len(keyword) == 0:
                break

            offset = struct.unpack("<I", idx_data[null_pos + 1 : null_pos + 5])[0]
            length = struct.unpack("<I", idx_data[null_pos + 9 : null_pos + 13])[0]

            entries.append({"keyword": keyword, "offset": offset, "length": length})

            pos = null_pos + 13

        return entries

    def get_translation(self, dat_path, offset, length):
        """从数据文件获取翻译"""
        with open(dat_path, "rb") as f:
            f.seek(offset)
            data = f.read(length)
        return self.decode_entry(data)

    def decode_dictionary(self, dict_name, output_file=None):
        """解码整个词典"""
        if dict_name not in self.dictionaries:
            print(f"未知词典: {dict_name}")
            return

        idx_file, dat_file = self.dictionaries[dict_name]
        idx_path = os.path.join(self.dict_dir, idx_file)
        dat_path = os.path.join(self.dict_dir, dat_file)

        if not os.path.exists(idx_path) or not os.path.exists(dat_path):
            print(f"词典文件不存在: {dict_name}")
            return

        print(f"正在解码 {dict_name} 词典...")
        entries = self.parse_idx_file(idx_path)
        print(f"共 {len(entries)} 个词条")

        results = []
        for entry in entries:
            translation = self.get_translation(
                dat_path, entry["offset"], entry["length"]
            )
            # Split by tab to separate pinyin and translation
            parts = translation.split("\t", 1)
            if len(parts) > 1:
                results.append(
                    {
                        "keyword": entry["keyword"],
                        "pinyin": parts[0].strip(),
                        "translation": parts[1].strip(),
                    }
                )
            else:
                results.append(
                    {
                        "keyword": entry["keyword"],
                        "pinyin": "",
                        "translation": translation.strip(),
                    }
                )

        if output_file:
            with open(output_file, "w", encoding="utf-8") as f:
                for r in results:
                    f.write(f"{r['keyword']}\t{r['pinyin']}\t{r['translation']}\n")
            print(f"已保存到: {output_file}")

        return results

    def search(self, dict_name, keyword):
        """查询单词"""
        if dict_name not in self.dictionaries:
            print(f"未知词典: {dict_name}")
            return

        idx_file, dat_file = self.dictionaries[dict_name]
        idx_path = os.path.join(self.dict_dir, idx_file)
        dat_path = os.path.join(self.dict_dir, dat_file)

        entries = self.parse_idx_file(idx_path)

        # Binary search
        left, right = 0, len(entries) - 1
        while left <= right:
            mid = (left + right) // 2
            entry = entries[mid]
            if entry["keyword"] == keyword:
                translation = self.get_translation(
                    dat_path, entry["offset"], entry["length"]
                )
                return keyword, translation
            elif entry["keyword"] < keyword:
                left = mid + 1
            else:
                right = mid - 1

        return None


def main():
    dict_dir = "/mnt/workspace/uyghur_dataset/Bilkan"
    decoder = BilkanDecoder(dict_dir)

    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "list":
            print("可用词典:")
            for name in decoder.dictionaries:
                print(f"  - {name}")

        elif command == "decode":
            dict_name = sys.argv[2] if len(sys.argv) > 2 else "chuy"
            output = sys.argv[3] if len(sys.argv) > 3 else None
            decoder.decode_dictionary(dict_name, output)

        elif command == "search":
            dict_name = sys.argv[2] if len(sys.argv) > 2 else "chuy"
            keyword = sys.argv[3] if len(sys.argv) > 3 else ""
            result = decoder.search(dict_name, keyword)
            if result:
                print(f"关键词: {result[0]}")
                print(f"翻译: {result[1]}")
            else:
                print("未找到")

        else:
            print("用法:")
            print("  python bilkan_decoder.py list                    # 列出可用词典")
            print("  python bilkan_decoder.py decode [词典名] [输出文件]  # 解码词典")
            print("  python bilkan_decoder.py search [词典名] [关键词]   # 查询单词")
    else:
        # Test decode first dictionary
        print("测试解码 chuy (汉语→维吾尔语):")
        results = decoder.decode_dictionary("chuy")
        if results:
            print(f"\n前5个词条:")
            for r in results[:5]:
                print(f"  {r['keyword']}: {r['translation'][:30]}...")


if __name__ == "__main__":
    main()
