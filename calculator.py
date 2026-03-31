#!/usr/bin/env python3
"""只能进行 10 以内自然数加法的计算器。"""


def calculate_addition(a: int, b: int) -> int:
    """计算两个自然数的和，并限制在 10 以内。"""
    if not (isinstance(a, int) and isinstance(b, int)):
        raise ValueError("输入必须是整数。")
    if a < 0 or b < 0:
        raise ValueError("输入必须是自然数（>= 0）。")
    if a > 10 or b > 10:
        raise ValueError("每个加数都必须在 10 以内。")

    result = a + b
    if result > 10:
        raise ValueError("结果必须在 10 以内。")
    return result


def parse_expression(expression: str) -> tuple[int, int]:
    """解析形如 a+b 的表达式，且只允许加法。"""
    if "-" in expression or "*" in expression or "/" in expression:
        raise ValueError("只支持加法运算（+）。")

    parts = expression.split("+")
    if len(parts) != 2:
        raise ValueError("请输入形如 a+b 的表达式。")

    left, right = (part.strip() for part in parts)
    if not left.isdigit() or not right.isdigit():
        raise ValueError("加法元素必须是自然数。")

    return int(left), int(right)


def main() -> None:
    print("10 以内自然数加法计算器（仅支持 + ）")
    expression = input("请输入表达式（例如 3+4）：").strip()
    a, b = parse_expression(expression)
    print(f"结果：{calculate_addition(a, b)}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"输入错误：{exc}")
