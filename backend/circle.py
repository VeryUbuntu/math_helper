from sympy import symbols, Eq, solve, Rational, pi, sqrt, nsimplify
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io import BytesIO
from typing import Dict

# 设置中文字体（已完美兼容 Ubuntu 和 Windows）
plt.rcParams['font.sans-serif'] = ['SimHei', 'WenQuanYi Micro Hei', 'Noto Sans CJK JP', 'DejaVu Sans'] 
plt.rcParams['axes.unicode_minus'] = False 

class CircleModule:
    def __init__(self):
        pass

    def _format_value_smart(self, val) -> str:
        """智能转换成分数、整数或根号格式"""
        try:
            # 如果已经是 SymPy 对象，直接转为友好字符串
            if not isinstance(val, (int, float)):
                s = str(val)
                s = s.replace("sqrt", "√").replace("*", "")
                return s
            # 对浮点数，用 nsimplify 智能识别简分数/根号
            r = nsimplify(val)
            if r.is_Rational:
                num, den = r.p, r.q
                if den == 1: return f"{num}"
                return f"{num}/{den}"
            # 无理数（如 sqrt、π 的倍数）
            s = str(r)
            s = s.replace("sqrt", "√").replace("*", "")
            return s
        except Exception:
            return str(round(val, 4))

    def calculate_and_plot(self, x0: float, y0: float, r_val: float) -> Dict:
        fig = None
        try:
            if r_val <= 0:
                return {"error": "半径 r 必须大于 0"}

            # 使用 nsimplify 智能识别精确有理数/根号形式
            x0_sym = nsimplify(x0)
            y0_sym = nsimplify(y0)
            r_sym = nsimplify(r_val)

            # 1. 基础几何计算
            area_expr = pi * (r_sym ** 2)
            perimeter_expr = 2 * pi * r_sym
            
            # 转换为显示文本
            r_str = self._format_value_smart(r_sym)
            x0_str = self._format_value_smart(x0_sym)
            y0_str = self._format_value_smart(y0_sym)
            r2_str = self._format_value_smart(r_sym ** 2)

            # 规范圆的标准方程文本
            # 注意：abs 必须作用在符号值上，不能作用在已格式化的字符串上
            # （圆心为负时 abs("-2") 会抛 TypeError）
            x0_abs_str = self._format_value_smart(abs(x0_sym))
            y0_abs_str = self._format_value_smart(abs(y0_sym))
            part_x = f"(x - {x0_str})²" if x0_sym > 0 else f"(x + {x0_abs_str})²" if x0_sym < 0 else "x²"
            part_y = f"(y - {y0_str})²" if y0_sym > 0 else f"(y + {y0_abs_str})²" if y0_sym < 0 else "y²"
            eq_str = f"{part_x} + {part_y} = {r2_str}"

            # 周长和面积的符号文本
            double_r = 2 * r_sym
            double_r_str = self._format_value_smart(double_r)
            r2_pi_str = self._format_value_smart(r_sym ** 2)

            steps = [
                f"输入参数：圆心 C({x0_str}, {y0_str})，半径 r = {r_str}",
                f"1. 圆的标准方程为：{eq_str}",
                f"2. 周长公式 C = 2πr：C = 2 × π × {r_str} = {double_r_str}π ≈ {round(float(2*np.pi*r_val), 4)}",
                f"3. 面积公式 S = πr²：S = π × ({r_str})² = {r2_pi_str}π ≈ {round(float(np.pi*(r_val**2)), 4)}"
            ]

            # 2. 计算与坐标轴的交点
            x, y = symbols('x y')
            # 与 X 轴交点 (y=0)
            x_eq = Eq((x - x0_sym)**2 + (0 - y0_sym)**2, r_sym**2)
            # solve 可能返回复数根（圆与该轴不相交），必须只保留实根，
            # 否则下方会把 (-2√6·I, 0) 当成"交点"显示出来
            x_roots = [rt for rt in solve(x_eq, x) if rt.is_real]
            x_intercepts = [float(rt.evalf()) for rt in x_roots]
            x_intercepts_str = [self._format_value_smart(rt) for rt in x_roots]

            # 与 Y 轴交点 (x=0)
            y_eq = Eq((0 - x0_sym)**2 + (y - y0_sym)**2, r_sym**2)
            y_roots = [rt for rt in solve(y_eq, y) if rt.is_real]
            y_intercepts = [float(rt.evalf()) for rt in y_roots]
            y_intercepts_str = [self._format_value_smart(rt) for rt in y_roots]

            steps.append("4. 坐标轴交点计算：")
            steps.append(f"   令 y=0，得与 X 轴交点：{', '.join([f'({s}, 0)' for s in x_intercepts_str]) if x_intercepts_str else '无交点'}")
            steps.append(f"   令 x=0，得与 Y 轴交点：{', '.join([f'(0, {s})' for s in y_intercepts_str]) if y_intercepts_str else '无交点'}")

            # 3. 开始绘图
            fig, ax = plt.subplots(figsize=(8, 8))

            # 设定视窗范围，圆心四周留出 1.5 倍半径的均匀空间
            padding = r_val * 1.5
            xmin, xmax = x0 - padding, x0 + padding
            ymin, ymax = y0 - padding, y0 + padding
            ax.set_xlim(xmin, xmax)
            ax.set_ylim(ymin, ymax)
            
            # 💥 强制 1:1，确保圆不会扁
            ax.set_aspect('equal', adjustable='box')

            # 画圆
            theta = np.linspace(0, 2*np.pi, 200)
            circle_x = x0 + r_val * np.cos(theta)
            circle_y = y0 + r_val * np.sin(theta)
            ax.plot(circle_x, circle_y, 'b-', lw=2.5, label='圆 (Circle)')

            # 画圆心
            ax.plot(x0, y0, 'ro', markersize=8, label=f'圆心 C({x0_str}, {y0_str})')
            ax.text(x0, y0 + padding*0.04, f' C({x0_str}, {y0_str})', color='red', weight='bold', va='bottom', ha='center')

            # 画半径指示线
            rad_end_x = x0 + r_val * np.cos(np.pi / 4)
            rad_end_y = y0 + r_val * np.sin(np.pi / 4)
            ax.plot([x0, rad_end_x], [y0, rad_end_y], 'r--', lw=1.5)
            ax.text((x0 + rad_end_x)/2, (y0 + rad_end_y)/2 + padding*0.02, f'r={r_str}', color='red', fontsize=10, ha='right')

            # 标记坐标轴交点
            if x_intercepts:
                ax.plot(x_intercepts, [0]*len(x_intercepts), 'go', markersize=6)
            if y_intercepts:
                ax.plot([0]*len(y_intercepts), y_intercepts, 'go', markersize=6)

            # 规整坐标轴样式
            for spine in ['top', 'right', 'left', 'bottom']:
                ax.spines[spine].set_visible(False)
            
            ax.annotate('', xy=(xmax, 0), xytext=(xmin, 0), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.annotate('', xy=(0, ymax), xytext=(0, ymin), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.text(xmax - (xmax-xmin)*0.02, (ymax-ymin)*0.03 if ymax > 0 else -(ymax-ymin)*0.03, 'x', fontsize=12, fontstyle='italic', weight='bold', ha='right')
            ax.text((xmax-xmin)*0.02, ymax - (ymax-ymin)*0.03, 'y', fontsize=12, fontstyle='italic', weight='bold', va='top')
            
            if xmin < 0 < xmax and ymin < 0 < ymax:
                ax.text(-(xmax-xmin)*0.01, -(ymax-ymin)*0.02, 'O', fontsize=11, ha='right')

            ax.grid(True, linestyle='--', alpha=0.6)
            ax.set_title("圆的标准几何特征图像", fontsize=14, pad=15)
            ax.legend(fontsize=11, loc='upper right')

            # 输出
            buf = BytesIO()
            plt.savefig(buf, format='svg', bbox_inches='tight')
            buf.seek(0)
            svg_string = buf.read().decode('utf-8')
            plt.close(fig)

            return {
                "equation": eq_str,
                "center": f"({x0_str}, {y0_str})",
                "radius": r_str,
                "steps": steps,
                "plot_svg": svg_string
            }
        except Exception as e:
            import traceback
            print(traceback.format_exc())
            return {"error": f"圆模块内部错误: {str(e)}"}
        finally:
            # 成功与异常路径都必须释放 figure：pyplot 全局管理器会一直持有未关闭的 Figure
            if fig is not None:
                plt.close(fig)
