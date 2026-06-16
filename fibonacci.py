# الطريقة الاولى في الدرس (التعاودية)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# الطرقة الثانية من الدرس (الديناميكية)

def fibonacci(n):
    f = [0, 1]
    for i in range(2, n + 1):
        f.append(f[i - 1] + f[i - 2])
    return f[n]

print(fibonacci(5))