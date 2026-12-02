"""
初中代数（二）— 方程与不等式
==============================
包含：一元一次方程、二元一次方程组、一元一次不等式（组）
"""
import math
from typing import Dict
from sympy import symbols, Poly, oo, S, Union, Interval, solve_univariate_inequality
from sympy.core.relational import Relational
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from backend.algebra_utils import parse_expr, fmt_expr, normalize_expr, fig_to_svg

x, y = symbols("x y")

plt.rcParams["font.sans-serif"] = ["SimHei", "WenQuanYi Micro Hei", "Noto Sans CJK JP", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def _term(coef, var):
    if coef == 0:
        return ""
    if coef == 1:
        return var
    if coef == -1:
        return f"-{var}"
    return f"{fmt_expr(coef)}{var}"


def _linear_str(a, b, c):
    """把 a x + b y = c 格式化成初中习惯文本。"""
    terms = []
    if a != 0:
        terms.append(_term(a, "x"))
    if b != 0:
        t = _term(b, "y")
        if terms:
            terms.append(("+ " + t) if not t.startswith("-") else ("- " + t[1:]))
        else:
            terms.append(t)
    lhs = " ".join(terms) if terms else "0"
    return f"{lhs} = {fmt_expr(c)}"


def _mul_str(v):
    s = fmt_expr(v)
    return f"({s})" if s.startswith("-") else s


def _interval_str(iv):
    if iv is S.EmptySet:
        return "无解（空集）"
    if isinstance(iv, Union):
        return " 或 ".join(_interval_str(a) for a in iv.args)
    if iv.left == -oo and iv.right == oo:
        return "全体实数"
    left = "-∞" if iv.left == -oo else fmt_expr(iv.left)
    right = "+∞" if iv.right == oo else fmt_expr(iv.right)
    if iv.left == -oo:
        return f"x {'<' if iv.right_open else '≤'} {right}"
    if iv.right == oo:
        return f"x {'>' if iv.left_open else '≥'} {left}"
    lop = "<" if iv.left_open else "≤"
    rop = "<" if iv.right_open else "≤"
    return f"{left} {lop} x {rop} {right}"


class EquationsModule:

    # ----------------------------------------------------------------
    # ① 一元一次方程
    # ----------------------------------------------------------------
    def linear_equation(self, eq_text: str) -> Dict:
        try:
            s = normalize_expr(eq_text)
            if "=" not in s:
                return {"error": "请输入形如 2x + 3 = 7 的一元一次方程"}
            lhs_s, rhs_s = s.split("=", 1)
            lhs = parse_expr(lhs_s)
            rhs = parse_expr(rhs_s)
            expr = lhs - rhs
            poly = Poly(expr, x)
            if poly.total_degree() > 1:
                return {"error": "只支持一元一次方程（最高次数为 1）"}
            a = poly.coeff_monomial(x)
            b = poly.coeff_monomial(1)
            steps = [f"原方程：{fmt_expr(lhs)} = {fmt_expr(rhs)}"]
            if a == 0:
                if b == 0:
                    steps.append("1. 化简后得 0 = 0，方程有无穷多个解。")
                    return {"operation": "解一元一次方程", "result_text": "无穷多解", "solution": "无穷多解", "steps": steps}
                steps.append("1. 化简后 x 的系数为 0，且等式不成立，方程无解。")
                return {"operation": "解一元一次方程", "result_text": "无解", "solution": "无解", "steps": steps}
            steps.append("1. 移项：含 x 的项留在左边，常数项移到右边。")
            steps.append(f"2. 合并同类项：{_term(a, 'x')} = {fmt_expr(-b)}。")
            steps.append(f"3. 系数化为 1：x = ({fmt_expr(-b)}) ÷ ({fmt_expr(a)})。")
            sol = -b / a
            steps.append(f"4. 解得：x = {fmt_expr(sol)}。")
            return {
                "operation": "解一元一次方程",
                "result_text": f"x = {fmt_expr(sol)}",
                "solution": fmt_expr(sol),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"解方程失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ② 二元一次方程组
    # ----------------------------------------------------------------
    def _linear_coeffs(self, text: str):
        s = normalize_expr(text)
        if "=" not in s:
            raise ValueError("方程需要包含 '='")
        lhs_s, rhs_s = s.split("=", 1)
        lhs = parse_expr(lhs_s)
        rhs = parse_expr(rhs_s)
        p = Poly(lhs - rhs, x, y)
        if p.total_degree() > 1:
            raise ValueError("只支持二元一次方程")
        a = p.coeff_monomial(x)
        b = p.coeff_monomial(y)
        c = -p.coeff_monomial(1)
        return a, b, c

    def linear_system2(self, eq1_text: str, eq2_text: str) -> Dict:
        try:
            a1, b1, c1 = self._linear_coeffs(eq1_text)
            a2, b2, c2 = self._linear_coeffs(eq2_text)
            steps = [
                "1. 原方程组：",
                f"   ① {_linear_str(a1, b1, c1)}",
                f"   ② {_linear_str(a2, b2, c2)}",
            ]
            det = a1 * b2 - a2 * b1
            if det == 0:
                rx = c1 * b2 - c2 * b1
                ry = a1 * c2 - a2 * c1
                if rx == 0 and ry == 0:
                    steps.append("2. 两方程对应系数成比例，且常数项也成比例，方程组有无穷多组解。")
                    return {"operation": "解二元一次方程组", "result_text": "无穷多组解", "steps": steps}
                steps.append("2. 两方程对应系数成比例，但常数项不成比例，方程组无解。")
                return {"operation": "解二元一次方程组", "result_text": "无解", "steps": steps}
            x_sol = (c1 * b2 - c2 * b1) / det
            y_sol = (a1 * c2 - a2 * c1) / det
            steps.append(f"2. 加减消元：①×{_mul_str(b2)} - ②×{_mul_str(b1)} 消去 y，得：")
            steps.append(f"   {_term(det, 'x')} = {fmt_expr(c1 * b2 - c2 * b1)}。")
            steps.append(f"3. 解得：x = {fmt_expr(x_sol)}。")
            steps.append(f"4. 把 x = {fmt_expr(x_sol)} 代入①，解得：y = {fmt_expr(y_sol)}。")
            steps.append(f"5. 方程组的解：(x, y) = ({fmt_expr(x_sol)}, {fmt_expr(y_sol)})。")
            return {
                "operation": "解二元一次方程组",
                "result_text": f"(x, y) = ({fmt_expr(x_sol)}, {fmt_expr(y_sol)})",
                "x": fmt_expr(x_sol),
                "y": fmt_expr(y_sol),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"解方程组失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ③ 一元一次不等式（组）
    # ----------------------------------------------------------------
    def _draw_number_line(self, iv, title=""):
        fig = plt.figure(figsize=(8, 1.8))
        ax = fig.add_subplot(111)
        if iv is S.EmptySet:
            xmin, xmax = -4, 4
            ax.set_xlim(xmin, xmax)
            ax.set_ylim(-0.6, 0.6)
            for spine in ["top", "right", "left", "bottom"]:
                ax.spines[spine].set_visible(False)
            ax.axhline(0, color="black", lw=1.2)
            ax.annotate("", xy=(xmax, 0), xytext=(xmin, 0),
                        arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.set_yticks([])
            ax.set_xticks(list(range(xmin, xmax + 1)))
            ax.set_title("无解", fontsize=13)
            return fig_to_svg(fig)

        left, right = iv.left, iv.right
        bounds = [float(v) for v in (left, right) if v.is_finite]
        if bounds:
            xmin, xmax = min(bounds) - 2, max(bounds) + 2
        else:
            xmin, xmax = -4, 4
        ax.set_xlim(xmin, xmax)
        ax.set_ylim(-0.6, 0.6)
        for spine in ["top", "right", "left", "bottom"]:
            ax.spines[spine].set_visible(False)
        ax.axhline(0, color="black", lw=1.2)
        ax.annotate("", xy=(xmax, 0), xytext=(xmin, 0),
                    arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
        seg_left = xmin if left == -oo else float(left)
        seg_right = xmax if right == oo else float(right)
        ax.plot([seg_left, seg_right], [0, 0], color="#3182ce", lw=5,
                solid_capstyle="butt", alpha=0.85)
        if left.is_finite:
            ax.plot([float(left)], [0], marker="o", markersize=9,
                    mfc="#3182ce" if not iv.left_open else "white",
                    mec="#3182ce", mew=1.6)
        if right.is_finite:
            ax.plot([float(right)], [0], marker="o", markersize=9,
                    mfc="#3182ce" if not iv.right_open else "white",
                    mec="#3182ce", mew=1.6)
        ticks = [i for i in range(int(math.floor(xmin)), int(math.ceil(xmax)) + 1)
                 if xmin <= i <= xmax]
        ax.set_xticks(ticks)
        ax.set_yticks([])
        ax.set_title(title, fontsize=13)
        return fig_to_svg(fig)

    def linear_inequality(self, ineq1_text: str, ineq2_text: str = "") -> Dict:
        try:
            rel1 = parse_expr(ineq1_text)
            if not isinstance(rel1, Relational):
                return {"error": "请输入形如 2x - 3 > 1 的一元一次不等式"}
            sol1 = solve_univariate_inequality(rel1, x, relational=False)
            steps = [f"不等式①：{fmt_expr(rel1.lhs)} {rel1.rel_op} {fmt_expr(rel1.rhs)}"]

            if ineq2_text and ineq2_text.strip():
                rel2 = parse_expr(ineq2_text)
                if not isinstance(rel2, Relational):
                    return {"error": "不等式②格式不正确"}
                sol2 = solve_univariate_inequality(rel2, x, relational=False)
                sol = sol1.intersect(sol2)
                steps.append(f"不等式②：{fmt_expr(rel2.lhs)} {rel2.rel_op} {fmt_expr(rel2.rhs)}")
                steps.append(f"1. 解不等式①，得：{_interval_str(sol1)}。")
                steps.append(f"2. 解不等式②，得：{_interval_str(sol2)}。")
                steps.append("3. 取两个解集的公共部分（交集）。")
                steps.append(f"4. 不等式组的解集：{_interval_str(sol)}。")
                operation = "解一元一次不等式组"
                result_text = _interval_str(sol)
                title = f"不等式组的解集：{result_text}"
            else:
                sol = sol1
                steps.append(f"1. 移项，把含 x 的项移到左边，常数移到右边。")
                steps.append(f"2. 合并同类项。")
                steps.append(f"3. 系数化为 1（注意：两边同乘或同除负数时，不等号方向要改变）。")
                steps.append(f"4. 解集：{_interval_str(sol)}。")
                operation = "解一元一次不等式"
                result_text = _interval_str(sol)
                title = f"解集：{result_text}"

            return {
                "operation": operation,
                "result_text": result_text,
                "plot_svg": self._draw_number_line(sol, title),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"解不等式失败: {str(e)}"}
