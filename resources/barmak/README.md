# بارماق (Barmak)

维吾尔语翻译应用数据。

## 数据内容

| 文件 | 大小 | 说明 |
|------|------|------|
| model.dat | 9.3MB | 翻译模型 |
| core.dat | 11.9MB | 核心数据 |
| alot.dat | 10.8MB | 大量数据 |
| nuyghur.dat | 6.9MB | 维吾尔语数据 |
| ouyghur.dat | 14MB | 维吾尔语数据 |
| zhuyin.dat | 5MB | 注音数据 |
| zlsioh.dat | 56KB | 其他数据 |
| 26correctmodel.dat | 58KB | 纠错模型 |

## 字体 (fonts/)

| 文件 | 大小 |
|------|------|
| ALKATIP Kufi.TTF | 143KB |
| AlpbayKesme-Bold.ttf | 89KB |
| LamaSans-Medium.ttf | 160KB |
| Nurjanbay Alma Agma.ttf | 156KB |
| abasma.ttf | 143KB |
| firasans_black.ttf | 528KB |
| ... | (共多个字体) |

## 文件说明

```
uyghur_dataset/barmak/
├── model.dat           # 翻译模型
├── core.dat            # 核心数据
├── alot.dat            # 扩充数据
├── nuyghur.dat         # 维吾尔语数据
├── ouyghur.dat        # 维吾尔语数据  
├── zhuyin.dat         # 注音数据
├── zlsioh.dat         # 其他数据
├── 26correctmodel.dat # 纠错模型
├── fonts/             # 维吾尔语字体
│   ├── ALKATIP Kufi.TTF
│   ├── AlpbayKesme-Bold.ttf
│   └── ...
├── bk/
│   └── translate.js    # 翻译模块
└── china_city_data.json # 中国城市数据
```

## 说明

这是一个翻译应用，包含:
- 维汉翻译模型和数据
- 多个维吾尔语字体
- 离线翻译功能

.dat 文件为二进制格式，需要逆向分析对应APK来了解具体结构。
