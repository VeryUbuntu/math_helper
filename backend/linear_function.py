"""
初中函数 — 一次函数（含正比例函数）
====================================
y = kx + b 的图像、斜率、截距、增减性与坐标轴交点。
"""
from typing import Dict
from sympy import Rational
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from backend.algebra_utils import setup_axes, fig_to_svg

plt.rcParams["font.sans-serif"] = ["SimHei", "WenQuanYi Micro Hei", "Noto Sans CJK JP", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def _fmt_num(v):
    r = Rational(str(round(v, 6)))
    return str(r.p) if r.q == 1 else f"{r.p}/{r.q}"


def _kterm(k):
    if k == 0:
        return "0"
    if k == 1:
        return "x"
    if k == -1:
        return "-x"
    return f"{_fmt_num(k)}x"


class LinearFunctionModule:

    def calculate_and_plot(self, k: float, b: float) -> Dict:
        fig = None
        try:
            if abs(k) < 1e-8:
                expr = f"y = {_fmt_num(b)}"
            elif abs(b) < 1e-8:
                expr = f"y = {_kterm(k)}"
            else:
                sign = "+" if b > 0 else "-"
                expr = f"y = {_kterm(k)} {sign} {_fmt_num(abs(b))}"

            if abs(k) < 1e-8:
                monotonicity = "常数函数（图像平行于 x 轴）"
            elif k > 0:
                monotonicity = "增函数（图像从左到右上升）"
            else:
                monotonicity = "减函数（图像从左到右下降）"

            y_intercept = f"(0, {_fmt_num(b)})"
            if abs(k) < 1e-8:
                x_intercept = "无（图像与 x 轴平行）" if abs(b) >= 1e-8 else "全体实数（图像与 x 轴重合）"
                x_intercept_val = None
            else:
                xi = -b / k
                x_intercept_val = float(xi)
                x_intercept = f"({_fmt_num(xi)}, 0)"

            steps = [
                f"1. 解析式：{expr}。",
                f"2. 斜率 k = {_fmt_num(k)}：{monotonicity}。",
                f"3. 截距 b = {_fmt_num(b)}：图像与 y 轴交于点 {y_intercept}。",
                f"4. 与 x 轴交点：{x_intercept}。",
            ]
            if abs(k) < 1e-8 and abs(b) < 1e-8:
                steps.append("5. 这是 x 轴本身（y = 0）。")

            # 绘图
            xmin, xmax = -6.0, 6.0
            y1 = k * xmin + b
            y2 = k * xmax + b
            ymin = min(y1, y2, 0.0) - 2.0
            ymax = max(y1, y2, 0.0) + 2.0

            fig = plt.figure(figsize=(8, 8))
            ax = fig.add_subplot(111)
            setup_axes(ax, xmin, xmax, ymin, ymax)
            ax.set_aspect("equal", adjustable="box")

            x_vals = np.linspace(xmin, xmax, 400)
            y_vals = k * x_vals + b
            ax.plot(x_vals, y_vals, "b-", lw=2.5, label=expr)

            if ymin <= b <= ymax:
                ax.plot([0], [b], "ro", markersize=8, label="与 y 轴交点")
            if x_intercept_val is not None and xmin <= x_intercept_val <= xmax:
                ax.plot([x_intercept_val], [0], "go", markersize=8, label="与 x 轴交点")

            ax.set_title("一次函数图像", fontsize=14, pad=15)
            ax.legend(fontsize=11, loc="best")

            return {
                "equation": expr,
                "k": _fmt_num(k),
                "b": _fmt_num(b),
                "slope": _fmt_num(k),
                "y_intercept": y_intercept,
                "x_intercept": x_intercept,
                "monotonicity": monotonicity,
                "steps": steps,
                "plot_svg": fig_to_svg(fig),
            }
        except Exception as e:
            return {"error": f"一次函数计算失败: {str(e)}"}
        finally:
            if fig is not None:
                plt.close(fig)
