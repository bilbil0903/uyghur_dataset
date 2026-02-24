# dict.db 数据库用法

## 概述
dict.db 是一个 SQLite 数据库，包含中文、维吾尔语、英文之间的词典数据。

## 数据库结构

### 表及字段

| 表名 | 字段1 | 字段2 | 说明 |
|------|-------|-------|------|
| cn_ug | cn | ug | 中文 → 维吾尔语 |
| ug_cn | ug | cn | 维吾尔语 → 中文 |
| ug_ug | ug1 | ug2 | 维吾尔语解释 |
| cn_cn | cn1 | cn2 | 中文解释 |
| en_ug | en | ug | 英文 → 维吾尔语 |
| ug_en | ug | en | 维吾尔语 → 英文 |

## 使用示例

### Python
```python
import sqlite3

conn = sqlite3.connect('dict.db')
cursor = conn.cursor()

# 中文到维吾尔语查询
cursor.execute("SELECT ug FROM cn_ug WHERE cn LIKE ?", ('你好',))
result = cursor.fetchone()

# 维吾尔语到中文查询  
cursor.execute("SELECT cn FROM ug_cn WHERE ug LIKE ?", ('ياخشىمۇسىز',))
result = cursor.fetchone()

conn.close()
```

### Android/Java
```java
SQLiteDatabase db = SQLiteDatabase.openOrCreateDatabase("dict.db", null);

// 查询中文到维吾尔语
Cursor c = db.rawQuery("SELECT * FROM cn_ug WHERE cn LIKE ?", new String[]{"你好%"});
```

## 注意事项
- 数据库中的文本使用 UTF-8 编码
- 维吾尔语使用 Arabic 脚本
- 搜索时使用 LIKE 进行模糊匹配
