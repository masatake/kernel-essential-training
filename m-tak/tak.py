def tak(x: int, y: int, z: int):
    if x <= y:
        return y
    return tak(tak(x - 1, y, z),
               tak(y - 1, z, x),
               tak(z - 1, x, y))

# $ grep 'model name' /proc/cpuinfo | uniq
# model name	: Intel(R) Xeon(R) CPU E5-2687W v3 @ 3.10GHz
#
# $ time python tak.py
# python tak.py  5.67s user 0.01s system 99% cpu 5.713 total
#
# $ time python tak.py 12 8 0
# python tak.py 12 8 0  1.00s user 0.01s system 98% cpu 1.019 total

# 2 times
# $ time printf "a\nb\n" | python tak.py - 12 8 0
# printf "a\nb\n"  0.00s user 0.00s system 56% cpu 0.007 total
# python tak.py - 12 8 0  1.96s user 0.01s system 99% cpu 1.986 total

# 3 times
# time printf "a\nb\nc\n" | python tak.py - 12 8 0
# printf "a\nb\nc\n"  0.00s user 0.00s system 42% cpu 0.007 total
# python tak.py - 12 8 0  2.95s user 0.01s system 99% cpu 2.978 total

# 5 times with default arguments:
# $ time seq 1 5 | python tak.py -
# seq 1 5  0.00s user 0.00s system 53% cpu 0.009 total
# python tak.py -  28.71s user 0.02s system 99% cpu 28.896 total

# 第1引数が - の場合、標準入力か1行毎に読み、その行は使用せずに takを呼出す。
# 残りの引数が3つ、整数を与えるとx, y, zとしてtakを呼出す。
import sys
def main():
    if len(sys.argv) == 0:
        tak(13, 8, 0)
    elif len(sys.argv) == 4:
        tak(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
    elif len(sys.argv) == 2 and sys.argv[1] == "-":
        for line in sys.stdin:
            tak(13, 8, 0)
    elif len(sys.argv) == 5 and sys.argv[1] == "-":
        for line in sys.stdin:
            tak(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
            
    else:
        raise ValueError("Unexpected number of arguments")
    
if __name__ == "__main__":
    main()
