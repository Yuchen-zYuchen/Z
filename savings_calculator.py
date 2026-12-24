"""我的第一个小程序：储蓄目标计算器。

运行方法：
    python savings_calculator.py
"""

import math


def ask_number(prompt):
    """向用户询问一个正数；输入不正确时请用户重新输入。"""
    while True:
        text = input(prompt).strip()
        try:
            number = float(text)
        except ValueError:
            print("请输入数字，例如 5000。")
            continue

        if number <= 0:
            print("请输入大于 0 的数字。")
            continue

        return number


def main():
    print("=== 储蓄目标计算器 ===")
    monthly_saving = ask_number("你每月能存多少钱（元）？")
    months = int(ask_number("你计划存多少个月？"))
    target = ask_number("你的储蓄目标是多少钱（元）？")

    total = monthly_saving * months
    gap = target - total

    print()
    print(f"按每月存 {monthly_saving:,.0f} 元计算，{months} 个月一共能存 {total:,.0f} 元。")

    if gap <= 0:
        print(f"恭喜，你可以达到 {target:,.0f} 元的目标，还能多存 {-gap:,.0f} 元。")
    else:
        months_needed = math.ceil(gap / monthly_saving)
        print(f"距离 {target:,.0f} 元的目标还差 {gap:,.0f} 元。")
        print(f"如果每月存钱金额不变，还需要多存大约 {months_needed} 个月。")


if __name__ == "__main__":
    main()
