def greatest_common_divisor(a, b):
    if a % b == 0:
        return b
    else:
        return greatest_common_divisor(b, a % b)

def main():
    print(greatest_common_divisor(6, 15))

if __name__ == '__main__':
    main()