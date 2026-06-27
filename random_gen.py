#!/usr/bin/env python3
"""
随机数生成器 - Random Number Generator
用法:
  python random_gen.py                    -> 输出 1-100 之间的随机数
  python random_gen.py 1 50              -> 输出 1-50 之间的随机数
  python random_gen.py 1 100 5           -> 输出 5 个 1-100 之间的随机数
  python random_gen.py --help            -> 显示帮助
"""

import random
import sys
import argparse

VERSION = "1.1.0"

def main():
    parser = argparse.ArgumentParser(
        description="随机数生成器 - 生成指定范围内的随机整数",
        epilog="示例: python random_gen.py 10 99 3  生成 3 个 10~99 的随机数"
    )
    parser.add_argument("min", nargs="?", type=int, default=1,
                        help="最小值（默认 1）")
    parser.add_argument("max", nargs="?", type=int, default=100,
                        help="最大值（默认 100）")
    parser.add_argument("count", nargs="?", type=int, default=1,
                        help="生成数量（默认 1）")
    parser.add_argument("--version", "-v", action="store_true",
                        help="显示版本号")

    args = parser.parse_args()

    if args.version:
        print("random-number-generator v" + VERSION)
        return

    if args.min > args.max:
        print("错误: 最小值 (%d) 不能大于最大值 (%d)" % (args.min, args.max))
        sys.exit(1)

    if args.count < 1:
        print("错误: 数量必须 >= 1")
        sys.exit(1)

    if args.count == 1:
        num = random.randint(args.min, args.max)
        print("随机数: %d" % num)
    else:
        nums = [random.randint(args.min, args.max) for _ in range(args.count)]
        output = "随机数 (%d 个, %d~%d):" % (args.count, args.min, args.max)
        print(output)
        print("  " + "  ".join(str(n) for n in nums))

if __name__ == "__main__":
    main()
