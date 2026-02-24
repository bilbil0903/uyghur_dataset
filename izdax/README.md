# ئىزدەكس (Izdax)

维吾尔语输入法/翻译应用数据。

## 数据内容

### assets/ (47MB)

包含大量动画、配置文件等资源

### data/ (275KB)

| 文件 | 大小 | 说明 |
|------|------|------|
| chinese.dict | 23KB | 中文词典 |
| pinyin.dict | 229KB | 拼音词典 |
| mutil_pinyin.dict | 17KB | 多音字词典 |

### pinyindb/

拼音数据库，包含:
- multi_pinyin.txt
- pinyin_gwoyeu_mapping.xml
- pinyin_mapping.xml
- unicode_to_hanyu_pinyin.txt

### fonts/ (字体)

| 文件 | 大小 |
|------|------|
| ALKATIP Basma Tom.TTF | 59KB |
| AlpEkran.ttf | 96KB |
| IzdaxSkin.ttf | 103KB |
| izdax Ekran.ttf | 94KB |
| izdax-Chasa Qara.otf | 54KB |
| izdax-Kasma.otf | 83KB |
| izdax-Merdane.otf | 111KB |
| izdax-Omak.otf | 68KB |
| izdax-Qara Tom.otf | 78KB |
| izdax-Qolyazma.otf | 80KB |
| izdax-Tom.otf | 69KB |
| izdax.otf | 73KB |
| UKIJTOR.TTF | 100KB |

## 文件说明

```
uyghur_dataset/izdax/
├── assets/             # 47MB 资源文件
│   ├── fonts/         # 维吾尔语字体
│   └── *.json/zip    # 动画配置
├── data/              # 词典数据
│   ├── chinese.dict
│   ├── pinyin.dict
│   └── mutil_pinyin.dict
└── pinyindb/          # 拼音数据库
    ├── multi_pinyin.txt
    ├── pinyin_gwoyeu_mapping.xml
    ├── pinyin_mapping.xml
    └── unicode_to_hanyu_pinyin.txt
```

## 说明

这是一个维吾尔语输入法应用，包含:
- 维吾尔语字体
- 中文/拼音词典
- 输入法相关资源
