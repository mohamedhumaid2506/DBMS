def add_sub(a, b, op, signed=True):
    if not signed:
        a &= 0xFFFFFFFF
        b &= 0xFFFFFFFF
    return a + b if op == 'add' else a - b

def sequential_multiplication(a, b, signed=True):
    if not signed:
        a &= 0xFFFFFFFF
        b &= 0xFFFFFFFF
    result = 0
    for _ in range(abs(b)):
        result += a
    return result if b >= 0 or not signed else -result

def booth_multiplication(a, b):
    m, r, x, y, result, prev = a, b, abs(a), abs(b), 0, 0
    for _ in range(y.bit_length() + 1):
        if (y & 1) == 1 and prev == 0:
            result -= x
        elif (y & 1) == 0 and prev == 1:
            result += x
        x <<= 1
        prev = y & 1
        y >>= 1
    return -result if (a < 0) ^ (b < 0) else result

def bit_multiplication(a, b, signed=True):
    if not signed:
        a &= 0xFFFFFFFF
        b &= 0xFFFFFFFF
    result, x, y, shift = 0, abs(a), abs(b), 0
    while y:
        if y & 1:
            result += x << shift
        y >>= 1
        shift += 1
    if signed and ((a < 0) ^ (b < 0)):
        result = -result
    return result

def bit_pair_multiplication(a, b, signed=True):
    if not signed:
        a &= 0xFFFFFFFF
        b &= 0xFFFFFFFF
    result, x, y, shift = 0, abs(a), abs(b), 0
    while y:
        pair = y & 3
        if pair == 1:
            result += x << shift
        elif pair == 2:
            result += x << (shift + 1)
        elif pair == 3:
            result += (x << shift) + (x << (shift + 1))
        y >>= 2
        shift += 2
    if signed and ((a < 0) ^ (b < 0)):
        result = -result
    return result

def restoring_division(dividend, divisor, signed=True):
    sign = -1 if signed and ((dividend < 0) ^ (divisor < 0)) else 1
    dividend, divisor = abs(dividend), abs(divisor)
    quotient, remainder = 0, 0
    for i in range(dividend.bit_length() - 1, -1, -1):
        remainder = (remainder << 1) | ((dividend >> i) & 1)
        remainder -= divisor
        if remainder < 0:
            remainder += divisor
            quotient <<= 1
        else:
            quotient = (quotient << 1) | 1
    return sign * quotient, remainder

def non_restoring_division(dividend, divisor, signed=True):
    sign = -1 if signed and ((dividend < 0) ^ (divisor < 0)) else 1
    dividend, divisor = abs(dividend), abs(divisor)
    quotient, remainder = 0, 0
    for i in range(dividend.bit_length() - 1, -1, -1):
        remainder = (remainder << 1) | ((dividend >> i) & 1)
        if remainder >= 0:
            remainder -= divisor
            quotient = (quotient << 1) | 1
        else:
            remainder += divisor
            quotient <<= 1
    if remainder < 0:
        remainder += divisor
    return sign * quotient, remainder

while True:
    print("\nMenu:")
    print("1. Addition and Subtraction")
    print("2. Sequential Multiplication")
    print("3. Booth's Multiplication")
    print("4. Bit Multiplication")
    print("5. Bit Pair Multiplication")
    print("6. Division (Restoring Method)")
    print("7. Division (Non-Restoring Method)")
    print("8. Exit")
    ch = int(input("Enter your choice: "))
    if ch == 8:
        break

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    s = input("Signed or Unsigned? (s/u): ").lower()
    signed = True if s == 's' else False

    if ch == 1:
        print("Addition:", add_sub(a, b, 'add', signed))
        print("Subtraction:", add_sub(a, b, 'sub', signed))
    elif ch == 2:
        print("Sequential Multiplication:", sequential_multiplication(a, b, signed))
    elif ch == 3:
        print("Booth's Multiplication:", booth_multiplication(a, b))
    elif ch == 4:
        print("Bit Multiplication:", bit_multiplication(a, b, signed))
    elif ch == 5:
        print("Bit Pair Multiplication:", bit_pair_multiplication(a, b, signed))
    elif ch == 6:
        q, r = restoring_division(a, b, signed)
        print("Restoring Division: Quotient =", q, "Remainder =", r)
    elif ch == 7:
        q, r = non_restoring_division(a, b, signed)
        print("Non-Restoring Division: Quotient =", q, "Remainder =", r)
    else:
        print("Invalid choice")
