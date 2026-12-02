"""
初中几何 — 弧长、扇形面积与圆锥
================================
弧长 l = nπr/180；扇形面积 S = nπr²/360 = lr/2；圆锥侧面积 πrl。
"""
from typing import Dict
from sympy import Rational, pi
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
from backend.algebra_utils import fmt_expr, fig_to_svg

plt.rcParams["font.sans-serif"] = ["SimHei", "WenQuanYi Micro Hei", "Noto Sans CJK JP", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def _fmt_num(v):
    r = Rational(str(round(v, 6)))
    return str(r.p) if r.q == 1 else f"{r.p}/{r.q}"


class CircleCalcModule:

    def calculate(self, r: float, n: float, l: float = 0.0) -> Dict:
        fig = None
        try:
            if r <= 0:
                return {"error": "半径 r 必须大于 0"}
            if n <= 0 or n > 360:
                return {"error": "圆心角 n 必须在 0° 到 360° 之间"}
            r_sym = Rational(str(round(r, 6)))
            n_sym = Rational(str(round(n, 6)))
            arc = n_sym * pi * r_sym / 180
            sector = n_sym * pi * r_sym ** 2 / 360
            arc_str, sector_str = fmt_expr(arc), fmt_expr(sector)

            steps = [
                f"1. 已知半径 r = {_fmt_num(r)}，圆心角 n = {_fmt_num(n)}°。",
                f"2. 弧长 l = nπr/180 = {arc_str}。",
                f"3. 扇形面积 S = nπr²/360 = {sector_str}。",
            ]
            result_text = f"弧长 l = {arc_str}\n扇形面积 S = {sector_str}"

            cone = None
            if l > 0:
                l_sym = Rational(str(round(l, 6)))
                lateral = pi * r_sym * l_sym
                total = lateral + pi * r_sym ** 2
                cone = {
                    "lateral": fmt_expr(lateral),
                    "total": fmt_expr(total),
                }
                steps.append(f"4. 圆锥母线长 L = {_fmt_num(l)}。")
                steps.append(f"5. 圆锥侧面积 = πrL = {cone['lateral']}。")
                steps.append(f"6. 圆锥全面积 = 侧面积 + 底面积 = {cone['total']}。")
                result_text += f"\n圆锥侧面积 = {cone['lateral']}\n圆锥全面积 = {cone['total']}"

            # 画扇形
            fig = plt.figure(figsize=(7, 7))
            ax = fig.add_subplot(111)
            ax.set_xlim(-r * 1.25, r * 1.25)
            ax.set_ylim(-r * 1.25, r * 1.25)
            ax.set_aspect("equal", adjustable="box")
            for spine in ["top", "right", "left", "bottom"]:
                ax.spines[spine].set_visible(False)
            wedge = Wedge((0, 0), r, 0, n, facecolor="#90cdf4", edgecolor="#2b6cb0", lw=2, alpha=0.85)
            ax.add_patch(wedge)
            ax.plot([0, r], [0, 0], color="#2b6cb0", lw=2)
            ax.text(r * 0.45, r * 0.08, f"r = {_fmt_num(r)}", fontsize=12, color="#2b6cb0")
            ax.text(r * 0.12, r * 0.14, f"n = {_fmt_num(n)}°", fontsize=12, color="#1a365d")
            ax.set_title("扇形示意图", fontsize=14, pad=15)

            out = {
                "operation": "弧长、扇形与圆锥",
                "result_text": result_text,
                "arc_length": arc_str,
                "sector_area": sector_str,
                "steps": steps,
                "plot_svg": fig_to_svg(fig),
            }
            if cone:
                out.update(cone)
            return out
        except Exception as e:
            return {"error": f"圆的计算失败: {str(e)}"}
        finally:
            if fig is not None:
                plt.close(fig)
