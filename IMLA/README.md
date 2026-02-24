# IMLA 维吾尔语词典

## 简介
Uighursoft IMLA 办公软件内置词典数据。

## 文件
- `UIGHUR.DAT` - 词典数据文件 (4.3 MB)
- `decode_uighur_dat.py` - 解码工具

## 数据格式

### 文件结构
```
偏移          大小          描述
0x00          16           魔术字符串: "Uighursoft IMLA\0"
0x18          4            数据区域偏移: 422376
0x1C          4            数据块数量: 6
0x671E8       4109055      数据区域
```

### 编码算法
- **密钥**: 0x10 (XOR)
- **编码**: UTF-16LE

## 解码方法

### 命令行
```bash
python decode_uighur_dat.py UIGHUR.DAT output.txt
```

### Python 代码
```python
def decode_uighur_dat(dat_file):
    with open(dat_file, 'rb') as f:
        data = f.read()
    
    data_offset = int.from_bytes(data[28:32], 'little')
    data_section = data[data_offset:]
    
    key = 0x10
    decoded = bytes([b ^ key for b in data_section])
    text = decoded.decode('utf-16le', errors='ignore')
    
    return text
```

## 6个数据块
对应 6 种语言方向：
- cn_ug (中文→维吾尔语)
- ug_cn (维吾尔语→中文)
- ug_ug (维吾尔语解释)
- cn_cn (中文解释)
- en_ug (英文→维吾尔语)
- ug_en (维吾尔语→英文)
