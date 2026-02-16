

def add(a: float, b: float) -> float:
    return a + b

def sub(a: float, b: float) -> float:
    return a - b

def mul(a: float, b: float) -> float:
    return a * b

def div(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("لا يمكن القسمة على صفر.")
    return a / b


def calculate(op: str, a: float, b: float) -> float:
    op = op.strip()
    if op == "+":
        return add(a, b)
    if op == "-":
        return sub(a, b)
    if op == "*":
        return mul(a, b)
    if op == "/":
        return div(a, b)
    raise ValueError("عملية غير صحيحة.")


def run_calculator() -> None:
    print("آلة حاسبة بسيطة (Python)")
    print("العمليات: +  -  *  /")
    print("اكتب q للخروج.\n")

    while True:
        op = input("اختر العملية (+, -, *, /) أو q: ").strip().lower()
        if op == "q":
            print("تم الخروج.")
            break

        if op not in ["+", "-", "*", "/"]:
            print("عملية غير صحيحة. حاول مرة أخرى.\n")
            continue

        try:
            a = float(input("أدخل الرقم الأول: ").strip())
            b = float(input("أدخل الرقم الثاني: ").strip())
        except ValueError:
            print("إدخال غير صالح. لازم تكتب رقم.\n")
            continue

        try:
            result = calculate(op, a, b)
            print(f"النتيجة: {result}\n")
        except ZeroDivisionError as e:
            print(f"خطأ: {e}\n")


if __name__ == "__main__":
    run_calculator()
