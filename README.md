# 维吾尔语数据集 (Uyghur Dataset)

本项目收集整理了多个维吾尔语相关的Android应用逆向分析资源，包括词典、输入法、驾考题库、学习资料等。

## 目录结构

```
uyghur_dataset/
├── resources/          # 主要资源集合
│   ├── db/            # SQLite题库数据库
│   ├── db-ug/         # 维吾尔语题库
│   ├── barmak/        # Barmak驾考资源
│   ├── badam_keyboard/ # Badam输入法资源
│   ├── sql/           # SQL建表脚本
│   ├── json/          # JSON配置文件
│   ├── language/      # 多语言文件
│   ├── emoj/          # Emoji数据
│   └── media/         # 音频视频
├── Bilkan/           # Bilkan词典
├── IMLA/             # IMLA维吾尔词典
├── TilkanDict/       # Tilkan维吾尔词典
├── ime/              # IME输入法资源
├── izdax/            # Izdax学习应用
├── pdf/              # 维吾尔语PDF词典
├── shopurluq/       # 书籍应用
├── yoluchi/          # 工具书应用
└── README.md
```

## 资源汇总

### 1. 驾考题库 (resources/db/)
来自木仓科技驾考宝典维吾尔语版 APK。

| 文件 | 题型 | 题目数量 |
|------|------|----------|
| car.db | 私家车 | 2,734 |
| moto.db | 摩托车 | 1,414 |
| truck.db | 卡车 | 7,061 |
| bus.db | 公交车 | 6,033 |

**总计: 18,476题**

### 2. Barmak驾考资源 (resources/barmak/)
维吾尔语OCR识别和词典数据。

| 文件 | 大小 | 用途 |
|------|------|------|
| nuyghur.dat | 6.6MB | 新维吾尔词典 |
| ouyghur.dat | 13.3MB | 旧维吾尔词典 |
| zhuyin.dat | 4.8MB | 注音词典 |
| zlsioh.dat | 55KB | 拼音数据 |
| 26correctmodel.dat | 56KB | 字母纠正模型 |

### 3. Badam维吾尔语输入法 (resources/badam_keyboard/)
维吾尔语字体和拼音输入支持。

- 16个维吾尔语字体文件 (fonts/)
- 拼音数据 (pinyin.zip, 2.8MB)
- 拼音数据库 (pinyindb/)

### 4. Bilkan词典
维吾尔语-中文-英语多语言词典。

- chuy.dat (26MB) - 主词典
- uych.dat, enuy.dat - 维吾尔语/英语数据

### 5. IMLA维吾尔词典
- UIGHUR.DAT (4.5MB)

### 6. TilkanDict词典
- dict.db (157MB) - SQLite词典数据库

### 7. IME输入法资源 (ime/)
- 多个维吾尔语字体
- 键盘图片资源
- 企业版数据文件

### 8. Izdax学习应用 (izdax/)
- 维吾尔语学习应用
- OCR模型
- 表情包资源

### 9. PDF词典 (pdf/)
- 维吾尔语方言词典.pdf (4.3MB)
- 维吾尔语英语简明词典.pdf (68MB)
- 维汉大词典.pdf (103MB)

## 使用示例

### 读取驾考题库
```python
import sqlite3

conn = sqlite3.connect('resources/db/car.db')
cursor = conn.cursor()
cursor.execute('SELECT COUNT(*) FROM t_question')
print(f"题目数量: {cursor.fetchone()[0]}")
conn.close()
```

### 读取TilkanDict词典
```python
import sqlite3

conn = sqlite3.connect('TilkanDict/dict.db')
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print("Tables:", cursor.fetchall())
conn.close()
```

## 下载说明

本项目文件较大(约878MB)，已分割为多个压缩包上传。

### Release下载
访问: https://github.com/bilbil0903/uyghur_dataset/releases/tag/v1.0

### 合并命令
```bash
# 下载所有压缩包后
cat uyghur_dataset.tar.gz.part_* > uyghur_dataset.tar.gz
tar -xzvf uyghur_dataset.tar.gz
```

## 注意事项

1. 部分数据文件使用自定义二进制格式，需要逆向分析
2. 数据库可直接使用 sqlite3 读取
3. 字体文件支持 FreeType 库读取
4. 部分资源可能存在版权问题，仅供学习研究使用

## License

仅供学习研究使用。
