"""
初中代数 — 整式、分式与二次根式
================================
包含：整式乘除与因式分解、分式与分式方程、二次根式化简
"""
from typing import Dict
from sympy import symbols, factor, expand, simplify, cancel, together, radsimp, Eq, solve
from backend.algebra_utils import parse_expr, fmt_expr, normalize_expr

x = symbols("x")


class AlgebraExpressionsModule:

    # ----------------------------------------------------------------
    # ① 整式乘除与因式分解
    # ----------------------------------------------------------------
    def polynomial(self, expr_text: str, mode: str = "factor") -> Dict:
        try:
            expr = parse_expr(expr_text)
            if mode == "factor":
                result = factor(expr)
                steps = [
                    f"原式：{fmt_expr(expr)}",
                    "1. 观察各项，若有公因式先提取公因式。",
                    "2. 剩余部分对照乘法公式（平方差 / 完全平方）或十字相乘分解。",
                    f"3. 因式分解结果：{fmt_expr(result)}",
                ]
                operation = "整式因式分解"
            else:
                result = expand(expr)
                steps = [
                    f"原式：{fmt_expr(expr)}",
                    "1. 按乘法分配律逐项相乘。",
                    "2. 合并同类项，化为最简多项式。",
                    f"3. 展开结果：{fmt_expr(result)}",
                ]
                operation = "整式乘法展开"
            return {
                "operation": operation,
                "result_text": fmt_expr(result),
                "result": fmt_expr(result),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"整式计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ② 分式化简与分式方程
    # ----------------------------------------------------------------
    def rational(self, expr_text: str, mode: str = "simplify") -> Dict:
        try:
            if mode == "solve":
                s = normalize_expr(expr_text)
                if "=" not in s:
                    return {"error": "解分式方程时请输入形如 1/x = 2/(x+1) 的等式"}
                lhs_s, rhs_s = s.split("=", 1)
                lhs = parse_expr(lhs_s)
                rhs = parse_expr(rhs_s)
                expr = lhs - rhs
                num, den = together(expr).as_numer_denom()
                candidates = solve(num, x)
                valid, extraneous = [], []
                for c in candidates:
                    try:
                        if den.subs(x, c) == 0:
                            extraneous.append(c)
                        else:
                            valid.append(c)
                    except Exception:
                        valid.append(c)
                steps = [
                    f"原方程：{fmt_expr(lhs)} = {fmt_expr(rhs)}",
                    f"1. 移项，得：{fmt_expr(expr)} = 0。",
                    f"2. 通分，得：{fmt_expr(together(expr))} = 0。",
                    "3. 方程两边同乘最简公分母，化为整式方程求解。",
                    f"4. 候选解：{', '.join(fmt_expr(c) for c in candidates) if candidates else '无'}。",
                ]
                if extraneous:
                    steps.append(f"5. 检验：{', '.join(fmt_expr(c) for c in extraneous)} 使分母为 0，是增根，舍去。")
                if valid:
                    steps.append(f"6. 原分式方程的解：x = {', '.join(fmt_expr(c) for c in valid)}。")
                    result_text = "x = " + ", ".join(fmt_expr(c) for c in valid)
                else:
                    steps.append("6. 原分式方程无解。")
                    result_text = "无解"
                return {
                    "operation": "分式方程求解",
                    "result_text": result_text,
                    "solution": [fmt_expr(c) for c in valid],
                    "extraneous": [fmt_expr(c) for c in extraneous],
                    "steps": steps,
                }

            expr = parse_expr(expr_text)
            result = cancel(together(expr))
            steps = [
                f"原式：{fmt_expr(expr)}",
                "1. 将分子、分母分别因式分解。",
                "2. 约去分子分母的公因式（注意分母不能为 0）。",
                f"3. 化简结果：{fmt_expr(result)}",
            ]
            return {
                "operation": "分式化简",
                "result_text": fmt_expr(result),
                "result": fmt_expr(result),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"分式计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ③ 二次根式化简
    # ----------------------------------------------------------------
    def radical(self, expr_text: str, mode: str = "simplify") -> Dict:
        try:
            original = normalize_expr(expr_text).replace("sqrt", "√").replace("*", "")
            expr = parse_expr(expr_text)
            if mode == "rationalize":
                result = radsimp(expr)
                steps = [
                    f"原式：{original}",
                    "1. 若分母含根式，分子分母同乘分母的有理化因式。",
                    "2. 分母化为有理数（平方差公式消除根号）。",
                    f"3. 化简结果：{fmt_expr(result)}",
                ]
                operation = "分母有理化"
            else:
                result = simplify(expr)
                steps = [
                    f"原式：{original}",
                    "1. 把被开方数分解成「平方因数 × 剩余因数」。",
                    "2. 将平方因数开方后提到根号外。",
                    "3. 合并同类二次根式。",
                    f"4. 化简结果：{fmt_expr(result)}",
                ]
                operation = "二次根式化简"
            return {
                "operation": operation,
                "result_text": fmt_expr(result),
                "result": fmt_expr(result),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"二次根式计算失败: {str(e)}"}
