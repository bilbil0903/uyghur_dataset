#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
维吾尔语驾考资源测试脚本
测试所有资源的可用性
"""

import os
import json
import sqlite3

RESOURCES_DIR = os.path.dirname(os.path.abspath(__file__))


def test_databases():
    """测试驾考题库数据库"""
    print("=" * 60)
    print("测试驾考题库数据库 (db/)")
    print("=" * 60)

    db_files = [
        ("db/car.db", "私家车题库"),
        ("db/moto.db", "摩托车题库"),
        ("db/truck.db", "卡车题库"),
        ("db/bus.db", "公交车题库"),
        ("db-ug/car.db", "维吾尔语题库"),
    ]

    for db_info in db_files:
        db_path = os.path.join(RESOURCES_DIR, db_info[0])
        name = db_info[1]

        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM t_question")
            count = cursor.fetchone()[0]
            print(f"✓ {name}: {count}题")
            conn.close()
        except Exception as e:
            print(f"✗ {name}: {e}")


def test_barmak_dat():
    """测试Barmak数据文件"""
    print("\n" + "=" * 60)
    print("测试Barmak数据文件 (barmak/)")
    print("=" * 60)

    barmak_dir = os.path.join(RESOURCES_DIR, "barmak")
    if not os.path.exists(barmak_dir):
        print("Barmak目录不存在")
        return

    for f in os.listdir(barmak_dir):
        if f.endswith(".dat"):
            full_path = os.path.join(barmak_dir, f)
            size = os.path.getsize(full_path)
            print(f"✓ {f}: {size / 1024 / 1024:.2f} MB")


def test_ocr_models():
    """测试OCR模型"""
    print("\n" + "=" * 60)
    print("测试OCR模型 (barmak/ocr_models/)")
    print("=" * 60)

    ocr_dir = os.path.join(RESOURCES_DIR, "barmak", "ocr_models")
    if not os.path.exists(ocr_dir):
        print("OCR目录不存在")
        return

    for f in os.listdir(ocr_dir):
        full_path = os.path.join(ocr_dir, f)
        size = os.path.getsize(full_path)
        lang = "维吾尔语" if "uyghur" in f else "中文"
        print(f"✓ {f}: {size / 1024 / 1024:.2f} MB ({lang})")


def test_json():
    """测试JSON文件"""
    print("\n" + "=" * 60)
    print("测试JSON配置文件")
    print("=" * 60)

    json_dir = os.path.join(RESOURCES_DIR, "json")
    for f in os.listdir(json_dir):
        if f.endswith(".json"):
            full_path = os.path.join(json_dir, f)
            size = os.path.getsize(full_path)
            print(f"✓ {f}: {size / 1024:.1f} KB")


def test_language():
    """测试语言文件"""
    print("\n" + "=" * 60)
    print("测试语言文件 (language/)")
    print("=" * 60)

    lang_dir = os.path.join(RESOURCES_DIR, "language")
    for f in os.listdir(lang_dir):
        if f.endswith(".json"):
            full_path = os.path.join(lang_dir, f)
            with open(full_path, "r", encoding="utf-8") as fp:
                data = json.load(fp)
            lang = {
                "ug.json": "维吾尔语",
                "ko.json": "哈萨克语",
                "en.json": "英语",
            }.get(f, f)
            print(f"✓ {lang}: {len(data)}条")


def test_media():
    """测试媒体文件"""
    print("\n" + "=" * 60)
    print("测试媒体文件 (media/)")
    print("=" * 60)

    media_dir = os.path.join(RESOURCES_DIR, "media")
    for f in os.listdir(media_dir):
        full_path = os.path.join(media_dir, f)
        size = os.path.getsize(full_path)
        print(f"✓ {f}: {size / 1024 / 1024:.2f} MB")


def test_query_sample():
    """测试数据库查询"""
    print("\n" + "=" * 60)
    print("测试题库查询示例")
    print("=" * 60)

    db_path = os.path.join(RESOURCES_DIR, "db", "car.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT _id, question, options, answer FROM t_question LIMIT 1")
    row = cursor.fetchone()

    if row:
        print(f"题目ID: {row[0]}")
        print(f"题目: {row[1][:50]}...")
        print(f"选项: {row[2]}")
        print(f"答案: {row[3]}")

    conn.close()


def test_badam_keyboard():
    """测试Badam键盘资源"""
    print("\n" + "=" * 60)
    print("测试Badam维吾尔语输入法 (badam_keyboard/)")
    print("=" * 60)

    badam_dir = os.path.join(RESOURCES_DIR, "badam_keyboard")
    if not os.path.exists(badam_dir):
        print("Badam键盘目录不存在")
        return

    fonts_dir = os.path.join(badam_dir, "fonts")
    if os.path.exists(fonts_dir):
        fonts = os.listdir(fonts_dir)
        print(f"✓ 字体文件: {len(fonts)}个")
        for f in fonts[:3]:
            size = os.path.getsize(os.path.join(fonts_dir, f))
            print(f"  - {f}: {size / 1024:.1f}KB")

    pinyin_dir = os.path.join(badam_dir, "pinyin")
    if os.path.exists(pinyin_dir):
        for f in os.listdir(pinyin_dir):
            size = os.path.getsize(os.path.join(pinyin_dir, f))
            print(f"✓ 拼音数据: {f} ({size / 1024:.1f}KB)")

    pinyindb_dir = os.path.join(badam_dir, "pinyindb")
    if os.path.exists(pinyindb_dir):
        print(f"✓ 拼音数据库: {len(os.listdir(pinyindb_dir))}个文件")
        for f in os.listdir(pinyindb_dir):
            size = os.path.getsize(os.path.join(pinyindb_dir, f))
            print(f"  - {f}: {size / 1024:.1f}KB")


def main():
    print("\n" + "=" * 60)
    print("维吾尔语驾考资源测试")
    print("=" * 60)
    print(f"资源目录: {RESOURCES_DIR}\n")

    test_databases()
    test_barmak_dat()
    test_ocr_models()
    test_json()
    test_language()
    test_media()
    test_badam_keyboard()
    test_query_sample()

    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)


if __name__ == "__main__":
    main()
