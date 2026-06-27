# 随机数生成器

一个简单好用的命令行随机数生成工具，用 Python 实现。

## 用法

```bash
# 生成 1~100 之间的随机数
python random_gen.py

# 生成 1~50 之间的随机数
python random_gen.py 1 50

# 生成 5 个 1~100 之间的随机数
python random_gen.py 1 100 5

# 查看版本
python random_gen.py --version
```

## 示例

```
$ python random_gen.py
随机数: 42

$ python random_gen.py 10 99 3
随机数 (3 个, 10~99):
  23  67  88
```

## 运行方式

- **Windows**: 双击 `idle.bat` 打开 IDLE -> File -> Open -> 选择 random_gen.py -> F5 运行
- **WSL/Linux**: `python3 random_gen.py`
- **直接运行**: `python random_gen.py`

## 许可

MIT
