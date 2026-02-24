# Bilkan 多语言词典

## 文件说明

### 原始APK
- `Bilkan.apk` - Bilkan多语言词典应用 (38MB)

### 词典数据 (dict_ceu/)
包含5个词典，共约37MB：

| 文件 | 说明 | 大小 | 词条数 |
|------|------|------|--------|
| chuy.dat | 汉语→维吾尔语 数据 | 26MB | 382,941 |
| chuy.idx | 汉语→维吾尔语 索引 | 9.5MB | 382,941 |
| uych.dat | 维吾尔语→汉语 数据 | 1.9MB | 82,460 |
| uych.idx | 维吾尔语→汉语 索引 | 3.1MB | 82,460 |
| enuy.dat | 英语→维吾尔语 数据 | 5.7MB | - |
| enuy.idx | 英语→维吾尔语 索引 | 2.9MB | - |
| uyen.dat | 维吾尔语→英语 数据 | 342KB | - |
| uyen.idx | 维吾尔语→英语 索引 | 572KB | - |
| uyuy.dat | 维吾尔语→维吾尔语 数据 | 8.5MB | - |
| uyuy.idx | 维吾尔语→维吾尔语 索引 | 1.1MB | - |

## 数据格式

### .idx 索引文件
- 编码: UTF-8
- 格式: 
  ```
  关键词 + \x00 + 4字节(offset) + 4字节(unknown) + 4字节(length)
  ```
- 每个字段:
  - 关键词: UTF-8编码的查询词
  - offset: 数据在.dat文件中的偏移位置 (小端序uint32)
  - unknown: 未知字段 (通常为0)
  - length: 数据长度 (小端序uint32)

### .dat 数据文件
- 编码: 自定义二进制格式
- 解码方式:
  1. 读取第一个字节作为XOR密钥
  2. 用该密钥对整个数据块进行XOR解密
  3. 解密后的数据以UTF-8编码
- 格式: `拼音 + \t + 翻译`

### 解码示例
```python
def decode_entry(data):
    key = data[0]  # 第一个字节作为XOR密钥
    decoded = bytes(b ^ key for b in data)
    return decoded.decode('utf-8', errors='replace')
```

## 使用方法

### 命令行解码
```bash
# 列出可用词典
python decode_bilkan.py list

# 解码词典
python decode_bilkan.py decode chuy          # 汉语→维吾尔语
python decode_bilkan.py decode uych          # 维吾尔语→汉语
python decode_bilkan.py decode enuy          # 英语→维吾尔语
python decode_bilkan.py decode uyen          # 维吾尔语→英语
python decode_bilkan.py decode uyuy          # 维吾尔语→维吾尔语

# 解码并保存到文件
python decode_bilkan.py decode chuy output.txt

# 查询单词
python decode_bilkan.py search chuy "你好"
```

### Python代码中使用
```python
from decode_bilkan import BilkanDecoder

decoder = BilkanDecoder('/path/to/Bilkan')

# 解码整个词典
results = decoder.decode_dictionary('chuy')

# 查询单词
result = decoder.search('chuy', '你好')
if result:
    print(f"关键词: {result[0]}")
    print(f"翻译: {result[1]}")
```

## 数据特点

1. 索引文件(.idx)未加密，可直接解析
2. 数据文件(.dat)使用XOR+UTF-8编码
3. 汉语→维吾尔语词典有382,941个词条
4. 支持离线查询

## 来源
- APK包名: net.uyghurdev.android.dict.ui
- 版本: 3.3.1
- 开发者: 喀什科苒电子商务有限公司
