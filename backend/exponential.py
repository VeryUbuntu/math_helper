"""
指数函数模块 — y = a^x / y = b·a^x 图像绘制与性质分析
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io import BytesIO
from typing import Dict
import math

plt.rcParams['font.sans-serif'] = ['SimHei', 'WenQuanYi Micro Hei', 'Noto Sans CJK JP', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False


class ExponentialModule:
    def __init__(self):
        pass

    def _format_value_smart(self, val) -> str:
        """格式化数值显示"""
        if not math.isfinite(val):
            return str(val)
        if val == int(val):
            return str(int(val))
        return f"{round(val, 4)}"

    def calculate_and_plot(self, a: float, b: float) -> Dict:
        fig = None
        try:
            if a <= 0 or abs(a - 1.0) < 1e-8:
                return {"error": "底数 a 必须大于 0 且不等于 1"}
            if b <= 0:
                return {"error": "系数 b 必须大于 0"}

            a_str = self._format_value_smart(a)
            b_str = "" if abs(b - 1.0) < 1e-8 else self._format_value_smart(b)

            # 构建解析式文本
            if abs(b - 1.0) < 1e-8:
                eq_str = f"y = {a_str}^x"
            else:
                eq_str = f"y = {b_str}·{a_str}^x"

            # 核心指标
            is_growth = a > 1
            growth_desc = "增函数（单调递增）" if is_growth else "减函数（单调递减）"

            # 特殊点
            point_0 = (0, b)  # x=0 时, y=b
            point_1 = (1, b * a)  # x=1 时, y=b·a

            # 值域
            value_range = f"(0, +∞)" if b > 0 else f"(-∞, 0)"

            # 生成步骤
            steps = [
                f"输入参数：底数 a = {a_str}，系数 b = {b_str if b_str else '1'}",
                f"1. 函数解析式：{eq_str}",
                f"2. 定义域：(-∞, +∞)，即全体实数 R",
                f"3. 值域：{value_range}（指数函数图像恒在 x 轴上方）",
                f"4. 单调性：因为 a = {a_str} {'> 1' if is_growth else '∈ (0,1)'}，所以函数为{ growth_desc }",
                f"5. 特殊点：恒过点 (0, {self._format_value_smart(b)})【因为任何非零数的 0 次幂等于 1】",
                f"6. 特殊点：恒过点 (1, {self._format_value_smart(b * a)})",
                f"7. 渐近线：当 x → -∞ 时，y → 0（x 轴为水平渐近线）"
            ]

            if is_growth:
                steps.append("   当 x → +∞ 时，y → +∞，图像沿右上方无限延伸")
            else:
                steps.append("   当 x → +∞ 时，y → 0，图像无限逼近 x 轴但不相交")

            # 绘图
            fig, ax = plt.subplots(figsize=(10, 7))

            # ⭐ 使用固定视窗范围 [-6, 6] x [-1, 10]
            # 这样改动参数 a、b 时，曲线变化一目了然
            XMIN, XMAX = -6, 6
            YMIN, YMAX = -1, 10

            x_vals = np.linspace(XMIN, XMAX, 800)
            y_vals = b * (a ** x_vals)

            # 裁剪过大的 y 值（使其不超出视窗太多，防止画布被撑）
            y_vals_plot = np.clip(y_vals, -100, 100)

            # 根据 a 选择颜色
            color = '#E53E3E' if is_growth else '#3182CE'

            ax.set_xlim(XMIN, XMAX)
            ax.set_ylim(YMIN, YMAX)

            # 设置 1:1 比例，便于观察曲线陡峭程度的变化
            ax.set_aspect('equal', adjustable='box')

            # 绘制坐标轴
            ax.axhline(y=0, color='gray', linestyle='-', lw=1.0, alpha=0.5)
            ax.axvline(x=0, color='gray', linestyle='-', lw=1.0, alpha=0.5)

            # 在视窗范围内筛选有效数据点
            mask = (y_vals_plot >= YMIN - 1) & (y_vals_plot <= YMAX * 2)
            x_plot = x_vals[mask]
            y_plot = y_vals_plot[mask]

            if len(x_plot) > 0:
                ax.plot(x_plot, y_plot, color=color, lw=2.5, label=f'y = {eq_str}')
            else:
                # 如果整条曲线都在视窗外，至少标个提示
                ax.text(0, 5, "曲线超出当前视窗范围", ha='center', fontsize=12, color='gray')

            # 标记渐近线（x 轴）
            ax.axhline(y=0, color='#FF69B4', linestyle='--', lw=1.2, alpha=0.6, label='渐近线 y=0')

            # 标记特殊点
            # (0, b)
            px0, py0 = point_0
            if YMIN <= py0 <= YMAX:
                ax.plot(px0, py0, 'ro', markersize=8)
                ax.text(px0 + 0.15, py0 + 0.3,
                        f'({px0}, {self._format_value_smart(py0)})', color='red', fontsize=10, weight='bold')

            # (1, b·a)
            px1, py1 = point_1
            if YMIN <= py1 <= YMAX:
                ax.plot(px1, py1, 'go', markersize=8)
                ax.text(px1 + 0.15, py1 + 0.3,
                        f'({px1}, {self._format_value_smart(py1)})', color='green', fontsize=10, weight='bold')

            # 坐标轴美化
            for spine in ['top', 'right', 'left', 'bottom']:
                ax.spines[spine].set_visible(False)

            ax.annotate('', xy=(XMAX, 0), xytext=(XMIN, 0),
                        arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.annotate('', xy=(0, YMAX), xytext=(0, YMIN),
                        arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.text(XMAX - (XMAX - XMIN) * 0.02, (YMAX - YMIN) * 0.03,
                    'x', fontsize=12, fontstyle='italic', weight='bold', ha='right')
            ax.text((XMAX - XMIN) * 0.02, YMAX - (YMAX - YMIN) * 0.03,
                    'y', fontsize=12, fontstyle='italic', weight='bold', va='top')

            if XMIN < 0 < XMAX and YMIN < 0 < YMAX:
                ax.text(-(XMAX - XMIN) * 0.01, -(YMAX - YMIN) * 0.02, 'O', fontsize=11, ha='right')

            # 添加水平参考线 y=1 和 y=b
            ax.axhline(y=1, color='gray', linestyle=':', lw=0.8, alpha=0.4)
            if abs(b - 1.0) > 1e-8:
                ax.axhline(y=b, color='orange', linestyle=':', lw=0.8, alpha=0.4)

            ax.grid(True, linestyle='--', alpha=0.4)
            ax.set_title(f"指数函数图像  {eq_str}", fontsize=14, pad=15)
            ax.legend(fontsize=11, loc='upper left')

            buf = BytesIO()
            plt.savefig(buf, format='svg', bbox_inches='tight')
            buf.seek(0)
            svg_string = buf.read().decode('utf-8')
            plt.close(fig)

            return {
                "equation": eq_str,
                "base": a_str,
                "coefficient": self._format_value_smart(b),
                "monotonicity": growth_desc,
                "value_range": value_range,
                "steps": steps,
                "plot_svg": svg_string
            }

        except Exception as e:
            import traceback
            print(traceback.format_exc())
            return {"error": f"指数函数模块内部错误: {str(e)}"}
        finally:
            # 成功与异常路径都必须释放 figure：pyplot 全局管理器会一直持有未关闭的 Figure
            if fig is not None:
                plt.close(fig)
