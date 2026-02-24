# ئىزدەكس (ime.apk)

维吾尔语输入法应用数据。

## 数据内容

### font/ (字体)

| 文件 | 大小 | 说明 |
|------|------|------|
| AlkatipBasmaTom.ttf | 60KB | 维吾尔语字体 |
| UKIJQolyazma.ttf | 108KB | 维吾尔语字体 |
| UKIJTor.ttf | 171KB | 维吾尔语字体 |
| Pinyin.ttf | 3MB | 拼音字体 |
| _H_Helvetica.ttc | 2.2MB | 字体集 |
| _H_HelveticaNeue.ttc | 2.3MB | 字体集 |

### fonts/

- alkatip_basma_tom.ttf (143KB)

### enterprise/ (38MB 数据)

| 文件 | 大小 | 说明 |
|------|------|------|
| py.data | 8.1MB | 拼音数据 |
| md.data | 7.1MB | 笔画数据 |
| xin.data | 3.7MB | 新疆数据 (维吾尔语?) |
| cell_xb.data | 5MB | 细胞词库 |
| arabic.data | 852KB | 阿拉伯语数据 |
| cj.data | 1.9MB | 词组数据 |
| en.data | 1.8MB | 英语数据 |
| hw.data | 2MB | HW数据 |
| foreign_farsi.data | 969KB | 波斯语数据 |
| foreign_malaysian.data | 779KB | 马来语数据 |
| foreign_thai.data | 1.6MB | 泰语数据 |
| foreign_vietnamese.data | 700KB | 越南语数据 |
| cell_1.data | 164KB | 细胞词库1 |
| cell_bq.data | 257KB | 细胞词库 |
| pt.data | 611KB | 葡萄牙语数据 |
| sk.data | 479KB | 斯洛伐克语数据 |
| sl.data | 997KB | 斯洛文尼亚语数据 |
| wb.data | 177KB | 五笔数据 |

### keybordImg/

键盘图片资源

## 文件说明

```
uyghur_dataset/ime/
├── font/              # 字体
│   ├── AlkatipBasmaTom.ttf
│   ├── Pinyin.ttf
│   ├── UKIJQolyazma.ttf
│   ├── UKIJTor.ttf
│   └── ...
├── fonts/             # 字体
├── enterprise/        # 38MB 数据文件
│   ├── py.data       # 拼音
│   ├── md.data       # 笔画
│   ├── xin.data      # 新疆数据
│   └── ...
└── keybordImg/       # 键盘图片
```

## 说明

这是ئىزدەكس维吾尔语输入法应用的数据，包含:
- 多个维吾尔语字体
- 多语言词库数据
- 拼音、笔画等输入数据

数据文件为二进制格式，需要逆向分析了解具体结构。
