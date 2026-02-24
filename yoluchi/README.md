# يولۇچى ( Yoluchi - 驾照考试)

维吾尔语驾照考试题库应用数据。

## 数据内容

| 类型 | 数量 |
|------|------|
| 总题数 | 1,963 |
| 图片数 | ~40 |
| 字体 | 2个 |

## 文件说明

```
uyghur_dataset/yoluchi/
├── yoluchi.db           # SQLite题库数据库
├── fonts/               # 维吾尔语字体
│   ├── DroidNaskh-Regular.ttf
│   └── UKIJTuT.ttf
├── images/              # 考试图片 (webp格式)
├── ishlitish/           # 维吾尔语学习内容
│   ├── index.html
│   ├── uyghur.js
│  ── setiwel └── img/
└ish/          # 打字练习
    ├── index.html
    ├── uyghur.js
    └── img/
```

## 数据库表结构

### ExamQuestion (题目)
| 字段 | 类型 | 说明 |
|------|------|------|
| ID | INTEGER | 主键 |
| Category | TEXT | 分类标签 |
| Question | BLOB | 题目内容 (加密) |
| AnswerA | BLOB | 选项A (加密) |
| AnswerB | BLOB | 选项B (加密) |
| AnswerC | BLOB | 选项C (加密) |
| AnswerD | BLOB | 选项D (加密) |
| Result | TEXT | 正确答案 |
| MediaType | INTEGER | 媒体类型 |
| TestType | INTEGER | 题目类型 |
| Wrong | boolean | 错题标记 |
| Explain | BLOB | 解析 (加密) |
| ChapterID | INTEGER | 章节ID |

## 使用方法

```python
# -*- coding: utf-8 -*-
import sqlite3

conn = sqlite3.connect('yoluchi.db')

# 查询所有题目
questions = conn.execute('''
    SELECT ID, Category, Result, ChapterID
    FROM ExamQuestion
    LIMIT 10
''').fetchall()

for q in questions:
    print(f'ID: {q[0]}, Category: {q[1]}, Result: {q[2]}, Chapter: {q[3]}')

conn.close()
```

## 可用数据

✅ Category (分类标签) - 正常显示  
✅ Result (答案) - 正常显示  
✅ ChapterID (章节ID) - 正常显示  
❌ Question/AnswerA-D (题目/选项) - BLOB加密

## 说明

题目内容使用与 shopurluq 相同的加密方式，需要逆向 APK 获取解码方法。
