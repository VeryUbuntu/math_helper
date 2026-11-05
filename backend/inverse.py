from sympy import symbols, Rational
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io import BytesIO
from typing import Dict

plt.rcParams['font.sans-serif'] = ['SimHei', 'WenQuanYi Micro Hei', 'Noto Sans CJK JP', 'DejaVu Sans'] 
plt.rcParams['axes.unicode_minus'] = False 

class InverseModule:
    def __init__(self):
        pass

    def _format_value_smart(self, val) -> str:
        try:
            r = Rational(str(val))
            num, den = r.p, r.q
            if den == 1: return f"{num}"
            return f"{num}/{den}"
        except Exception:
            return str(val)

    def calculate_and_plot(self, k_val: float) -> Dict:
        fig = None
        try:
            if abs(k_val) < 1e-8:
                return {"error": "比例系数 k 不能为 0，否则不是反比例函数"}

            k_sym = Rational(str(round(k_val, 6)))
            k_str = self._format_value_smart(k_sym)

            # 1. 整理学术步骤
            quadrant_str = "一、三" if k_val > 0 else "二、四"
            trend_str = "在每个象限内，y 随 x 的增大而减小" if k_val > 0 else "在每个象限内，y 随 x 的增大而增大"
            
            steps = [
                f"输入参数：比例系数 k = {k_str}",
                f"1. 反比例函数解析式为：y = {k_str} / x",
                f"2. 图像特征：因为 k = {k_str} {'大于 0' if k_val > 0 else '小于 0'}，所以双曲线分支位于第 {quadrant_str} 象限。",
                f"3. 增减性：{trend_str}。",
                f"4. 渐近线：图像无限趋近于 X 轴 (y=0) 和 Y 轴 (x=0)，但永远不会与它们相交。"
            ]

            # 2. 绘图
            fig, ax = plt.subplots(figsize=(8, 8))

            # 视窗自适应：根据 k 的大小动态决定跨度
            padding = max(6.0, abs(k_val) * 2.5)
            xmin, xmax = -padding, padding
            ymin, ymax = -padding, padding
            ax.set_xlim(xmin, xmax)
            ax.set_ylim(ymin, ymax)
            ax.set_aspect('equal', adjustable='box')

            # 双曲线需要分成两段画（避开 x = 0 断点）
            x_pos = np.linspace(padding * 0.02, xmax, 250)
            x_neg = np.linspace(xmin, -padding * 0.02, 250)
            
            # 绘制两支双曲线
            ax.plot(x_pos, k_val / x_pos, 'b-', lw=2.5, label=f'y = {k_str}/x')
            ax.plot(x_neg, k_val / x_neg, 'b-', lw=2.5)

            # 特征点标记（取 x=1, x=k 等整数点，让图更生动）
            test_pts = [1.0, float(k_val)] if abs(k_val) > 0.5 else [1.0]
            for tp in test_pts:
                # 正半轴点
                ax.plot(tp, k_val / tp, 'ro', markersize=6)
                ax.text(tp, k_val / tp + padding*0.03, f'({self._format_value_smart(tp)}, {self._format_value_smart(k_val/tp)})', color='red', fontsize=9, ha='center')
                # 负半轴对称点
                ax.plot(-tp, -k_val / tp, 'ro', markersize=6)
                ax.text(-tp, -k_val / tp - padding*0.05, f'({self._format_value_smart(-tp)}, {self._format_value_smart(-k_val/tp)})', color='red', fontsize=9, ha='center')

            # 坐标轴美化
            for spine in ['top', 'right', 'left', 'bottom']:
                ax.spines[spine].set_visible(False)
            ax.annotate('', xy=(xmax, 0), xytext=(xmin, 0), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.annotate('', xy=(0, ymax), xytext=(0, ymin), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.text(xmax - (xmax-xmin)*0.02, (ymax-ymin)*0.03 if ymax > 0 else -(ymax-ymin)*0.03, 'x', fontsize=12, fontstyle='italic', weight='bold', ha='right')
            ax.text((xmax-xmin)*0.02, ymax - (ymax-ymin)*0.03, 'y', fontsize=12, fontstyle='italic', weight='bold', va='top')
            if xmin < 0 < xmax and ymin < 0 < ymax:
                ax.text(-(xmax-xmin)*0.01, -(ymax-ymin)*0.02, 'O', fontsize=11, ha='right')

            ax.grid(True, linestyle='--', alpha=0.6)
            ax.set_title("反比例函数双曲线图像", fontsize=14, pad=15)
            ax.legend(fontsize=11, loc='upper right')

            buf = BytesIO()
            plt.savefig(buf, format='svg', bbox_inches='tight')
            buf.seek(0)
            svg_string = buf.read().decode('utf-8')
            plt.close(fig)

            return {
                "equation": f"y = {k_str}/x",
                "quadrant": quadrant_str,
                "steps": steps,
                "plot_svg": svg_string
            }
        except Exception as e:
            return {"error": f"反比例模块错误: {str(e)}"}
        finally:
            # 成功与异常路径都必须释放 figure：pyplot 全局管理器会一直持有未关闭的 Figure
            if fig is not None:
                plt.close(fig)

