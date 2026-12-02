"""
初中函数 — 平面直角坐标系
==========================
点坐标、象限、对称点、到坐标轴/原点的距离。
"""
from typing import Dict
from sympy import Rational, sqrt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from backend.algebra_utils import setup_axes, fig_to_svg, fmt_expr

plt.rcParams["font.sans-serif"] = ["SimHei", "WenQuanYi Micro Hei", "Noto Sans CJK JP", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def _fmt_num(v):
    r = Rational(str(round(v, 6)))
    return str(r.p) if r.q == 1 else f"{r.p}/{r.q}"


class CoordinateModule:

    def analyze(self, x0: float, y0: float) -> Dict:
        fig = None
        try:
            if x0 == 0 and y0 == 0:
                quadrant = "原点"
            elif x0 == 0:
                quadrant = "y 轴"
            elif y0 == 0:
                quadrant = "x 轴"
            elif x0 > 0 and y0 > 0:
                quadrant = "第一象限"
            elif x0 < 0 and y0 > 0:
                quadrant = "第二象限"
            elif x0 < 0 and y0 < 0:
                quadrant = "第三象限"
            else:
                quadrant = "第四象限"

            px, py = _fmt_num(x0), _fmt_num(y0)
            sym_x = f"({px}, {_fmt_num(-y0)})"
            sym_y = f"({_fmt_num(-x0)}, {py})"
            sym_o = f"({_fmt_num(-x0)}, {_fmt_num(-y0)})"

            dist_x = _fmt_num(abs(y0))
            dist_y = _fmt_num(abs(x0))
            dist_o = fmt_expr(sqrt(Rational(str(round(x0 * x0 + y0 * y0, 6)))))

            steps = [
                f"1. 点 P 的坐标为 ({px}, {py})。",
                f"2. 位置：{quadrant}。",
                f"3. 关于 x 轴对称：{sym_x}（纵坐标变号）。",
                f"4. 关于 y 轴对称：{sym_y}（横坐标变号）。",
                f"5. 关于原点对称：{sym_o}（横、纵坐标都变号）。",
                f"6. 到 x 轴距离 = |y| = {dist_x}；到 y 轴距离 = |x| = {dist_y}。",
                f"7. 到原点距离 = √(x² + y²) = {dist_o}。",
            ]

            # 绘图
            maxc = max(abs(x0), abs(y0), 1.0)
            pad = maxc * 0.6 + 1.5
            fig = plt.figure(figsize=(8, 8))
            ax = fig.add_subplot(111)
            setup_axes(ax, -pad, pad, -pad, pad)
            ax.set_aspect("equal", adjustable="box")

            pts = [
                (x0, y0, "P", "#e53e3e"),
                (x0, -y0, "P'", "#3182ce"),
                (-x0, y0, "P''", "#2f855a"),
                (-x0, -y0, "P'''", "#dd6b20"),
            ]
            for xv, yv, name, color in pts:
                ax.plot([xv], [yv], marker="o", markersize=8, color=color)
                ax.text(xv, yv, f" {name}", color=color, fontsize=11, weight="bold",
                        va="center", ha="left")

            ax.set_title("点的位置与对称点", fontsize=14, pad=15)

            return {
                "point": f"({px}, {py})",
                "quadrant": quadrant,
                "sym_x": sym_x,
                "sym_y": sym_y,
                "sym_origin": sym_o,
                "dist_x": dist_x,
                "dist_y": dist_y,
                "dist_origin": dist_o,
                "steps": steps,
                "plot_svg": fig_to_svg(fig),
            }
        except Exception as e:
            return {"error": f"坐标计算失败: {str(e)}"}
        finally:
            if fig is not None:
                plt.close(fig)
