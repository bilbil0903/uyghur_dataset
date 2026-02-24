# شوپۇرلۇق (驾考题库)

维吾尔语驾照考试题库数据集。

## 数据内容

| 类型 | 数量 |
|------|------|
| 总题数 | 5,463 |
| 图片数 | 311 |
| 章节数 | 27 |

## 章节分类

- 121: شوپۇرلۇق كىنىشكىسى ۋە ماتورلۇق قاتناش ۋاسىتىلىرىنى باشقۇرۇش بەلگىلىسمىسى (驾照和机动车驾驶证管理规定)
- 122: يول يۈرۈش شارائىتى ۋە يول يۈرۈش بەلگىلىسمىسى (道路通行条件及通行规定)
- 123: يول قاتناش بىخەتەرلىكى قانۇنىغا خىلاپ قىلمىشلار ۋە جازالاش (道路交通安全违法行为及处罚)
- ... 共27个章节

## 文件说明

```
uyghur_dataset/shopurluq/
├── shopurluq1708153781307.db  # SQLite题库
├── belge/                      # 考试图片 (311张)
│   ├── belge001.png
│   ├── belge002.png
│   └── ...
└── test.py                     # 使用示例
```

## 使用方法

```python
# -*- coding: utf-8 -*-
import sqlite3

conn = sqlite3.connect('shopurluq1708153781307.db')

# 查询题目
questions = conn.execute('''
    SELECT label, answer, option_a, option_b, option_c, option_d
    FROM t_question
    LIMIT 5
''').fetchall()

for q in questions:
    print(f'Label: {q[0]}, Answer: {q[1]}')

# 查询章节
chapters = conn.execute('SELECT title FROM t_chapter').fetchall()
for c in chapters:
    print(c[0])

# 查询图片说明
belge = conn.execute('SELECT * FROM qatnash_belge LIMIT 3').fetchall()
for b in belge:
    print(f'{b[1]}: {b[2]}')

conn.close()
```

## 数据库表结构

### t_question (题目)
- id, question_id, chapter_id, label, media_type, option_type
- question (BLOB, 加密), media_key, answer
- option_a/b/c/d (BLOB, 加密), explain (BLOB, 加密)
- keywords, assured_keywords, difficulty, wrong_rate

### t_chapter (章节)
- _id, title, chapter, count

### qatnash_belge (图片说明)
- ID, resim, text, category

### t_type (题型)
- id, type1, type2, name
