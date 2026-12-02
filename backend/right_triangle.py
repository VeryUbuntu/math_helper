"""
初中几何 — 锐角三角函数与解直角三角形
======================================
已知锐角求 sin/cos/tan；已知两条直角边解直角三角形。
"""
import math
from typing import Dict
from sympy import Rational, sin, cos, tan, atan, sqrt, pi, N
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from backend.algebra_utils import fmt_expr, fig_to_svg

plt.rcParams["font.sans-serif"] = ["SimHei", "WenQuanYi Micro Hei", "Noto Sans CJK JP", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def _fmt_num(v):
    r = Rational(str(round(v, 6)))
    return str(r.p) if r.q == 1 else f"{r.p}/{r.q}"


def _trig_val(angle_deg):
    """返回 sin/cos/tan 的展示文本（特殊角用精确值）。"""
    a = Rational(str(round(angle_deg, 6)))
    if a in {0, 30, 45, 60, 90}:
        rad = a * pi / 180
        s, c = sin(rad), cos(rad)
        t = tan(rad) if a != 90 else None
        return fmt_expr(s), fmt_expr(c), ("不存在" if t is None else fmt_expr(t))
    rad = a * pi / 180
    s = float(N(sin(rad), 6))
    c = float(N(cos(rad), 6))
    t = float(N(tan(rad), 6)) if abs(math.cos(math.radians(angle_deg))) > 1e-9 else None
    return (f"{s:.4f}", f"{c:.4f}", (f"{t:.4f}" if t is not None else "不存在"))


class RightTriangleModule:

    def calculate(self, mode: str, angle: float = 30.0, a: float = 3.0, b: float = 4.0) -> Dict:
        fig = None
        try:
            if mode == "values":
                if angle <= 0 or angle >= 90:
                    return {"error": "锐角 θ 必须在 0° 到 90° 之间（不含端点）"}
                s, c, t = _trig_val(angle)
                steps = [
                    f"1. 已知锐角 θ = {_fmt_num(angle)}°。",
                    f"2. sinθ = 对边 / 斜边 = {s}。",
                    f"3. cosθ = 邻边 / 斜边 = {c}。",
                    f"4. tanθ = 对边 / 邻边 = {t}。",
                ]
                result_text = f"sin {_fmt_num(angle)}° = {s}\ncos {_fmt_num(angle)}° = {c}\ntan {_fmt_num(angle)}° = {t}"
                return {
                    "operation": f"锐角三角函数值（θ = {_fmt_num(angle)}°）",
                    "result_text": result_text,
                    "sin": s,
                    "cos": c,
                    "tan": t,
                    "steps": steps,
                }

            # 解直角三角形：a、b 为两条直角边
            if a <= 0 or b <= 0:
                return {"error": "两条直角边必须大于 0"}
            a_sym = Rational(str(round(a, 6)))
            b_sym = Rational(str(round(b, 6)))
            c_sym = sqrt(a_sym ** 2 + b_sym ** 2)
            c_str = fmt_expr(c_sym)
            angle_A = float(N(atan(a_sym / b_sym) * 180 / pi, 6))  # 对边 a
            angle_B = 90.0 - angle_A
            steps = [
                f"1. 已知直角边 a = {_fmt_num(a)}，b = {_fmt_num(b)}。",
                f"2. 由勾股定理，斜边 c = √(a² + b²) = {c_str}。",
                f"3. tanA = a/b = {_fmt_num(a)}/{_fmt_num(b)}，故 ∠A ≈ {angle_A:.2f}°。",
                f"4. 两锐角互余，∠B = 90° - ∠A ≈ {angle_B:.2f}°。",
            ]
            result_text = f"斜边 c = {c_str}\n∠A ≈ {angle_A:.2f}°\n∠B ≈ {angle_B:.2f}°"

            # 绘制直角三角形（直角顶点在原点，直角边沿坐标轴）
            fig = plt.figure(figsize=(7, 7))
            ax = fig.add_subplot(111)
            maxv = max(a, b) * 1.25 + 1
            ax.set_xlim(-maxv * 0.15, maxv)
            ax.set_ylim(-maxv * 0.15, maxv)
            ax.set_aspect("equal", adjustable="box")
            for spine in ["top", "right", "left", "bottom"]:
                ax.spines[spine].set_visible(False)
            # 直角顶点 O，直角边 b（x 轴），直角边 a（y 轴），斜边 c
            ax.plot([0, b], [0, 0], "b-", lw=3)
            ax.plot([0, 0], [0, a], "g-", lw=3)
            ax.plot([b, 0], [0, a], "r-", lw=3)
            ax.text(b / 2, -maxv * 0.06, f"b = {_fmt_num(b)}", ha="center", fontsize=12, color="b")
            ax.text(-maxv * 0.06, a / 2, f"a = {_fmt_num(a)}", rotation=90, va="center", fontsize=12, color="g")
            ax.text(b / 2 + 0.2, a / 2 + 0.2, f"c = {c_str}", fontsize=12, color="r")
            ax.text(0, 0, "O", fontsize=12, va="top", ha="right")
            ax.set_title("直角三角形", fontsize=14, pad=15)

            return {
                "operation": "解直角三角形",
                "result_text": result_text,
                "a": _fmt_num(a),
                "b": _fmt_num(b),
                "c": c_str,
                "angle_A": f"{angle_A:.2f}",
                "angle_B": f"{angle_B:.2f}",
                "steps": steps,
                "plot_svg": fig_to_svg(fig),
            }
        except Exception as e:
            return {"error": f"三角函数计算失败: {str(e)}"}
        finally:
            if fig is not None:
                plt.close(fig)
