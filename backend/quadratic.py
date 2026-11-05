from sympy import symbols, Eq, solve, Rational, Integer
import numpy as np
import matplotlib
# 显式设置 Matplotlib 后端为 Agg
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io import BytesIO
from typing import Dict

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'WenQuanYi Micro Hei', 'Noto Sans CJK JP', 'DejaVu Sans'] 
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

class QuadraticModule:
    def __init__(self):
        self.x = symbols('x')
    
    def _format_expression(self, a: float, b: float, c: float) -> str:
        """辅助函数：动态规范地格式化二次方程/函数表达式"""
        def format_term(coef, var_str, is_first=False):
            if abs(coef) < 1e-8: return ""
            sign = "" if is_first else " + " if coef > 0 else " - "
            if is_first and coef < 0: sign = " - "
            abs_coef = abs(coef)
            coef_str = "" if (abs_coef == 1.0 and var_str != "") else f"{int(abs_coef)}" if abs_coef.is_integer() else f"{abs_coef}"
            return f"{sign}{coef_str}{var_str}"

        term_a = format_term(a, "x²", is_first=True)
        term_b = format_term(b, "x", is_first=(term_a == ""))
        if abs(c) < 1e-8:
            return f"{term_a}{term_b}" if (term_a or term_b) else "0"
        sign = " + " if c > 0 else " - "
        abs_c = abs(c)
        term_c = f"{int(abs_c)}" if abs_c.is_integer() else f"{abs_c}"
        return f"{term_a}{term_b}{sign}{term_c}"

    def _format_root_to_math_str(self, r) -> str:
        """美化：把 SymPy 的精确解转化成符合中学生习惯的文本格式"""
        s = str(r)
        s = s.replace("sqrt", "√")
        s = s.replace("*I", "i").replace("I", "i")
        s = s.replace("*", "")
        return s

    def _format_value_smart(self, val) -> str:
        """智能转换成分数或整数格式"""
        try:
            if isinstance(val, (float, int)):
                r = Rational(str(val))
            else:
                r = Rational(val)
                
            num, den = r.p, r.q
            if den == 1:
                return f"{num}"
            return f"{num}/{den}"
        except Exception:
            return self._format_root_to_math_str(val)

    def solve_and_plot(self, a: float, b: float, c: float) -> Dict:
        fig = None
        try:
            if abs(a) < 1e-8:
                return {"error": "a 不能为0，否则不是二次方程"}
            
            a_sym = Rational(str(round(a, 6)))
            b_sym = Rational(str(round(b, 6)))
            c_sym = Rational(str(round(c, 6)))
            
            discriminant = float(b_sym**2 - 4*a_sym*c_sym)
            
            eq = Eq(a_sym*self.x**2 + b_sym*self.x + c_sym, 0)
            roots = solve(eq, self.x)
            
            expr_str = self._format_expression(a, b, c)
            disc_str = self._format_value_smart(b_sym**2 - 4*a_sym*c_sym)
            
            steps = [
                f"原方程：{expr_str} = 0",
                f"确定系数：a = {self._format_value_smart(a_sym)}, b = {self._format_value_smart(b_sym)}, c = {self._format_value_smart(c_sym)}",
                f"1. 计算判别式：Δ = b² - 4ac = ({self._format_value_smart(b_sym)})² - 4 × ({self._format_value_smart(a_sym)}) × ({self._format_value_smart(c_sym)}) = {disc_str}"
            ]
            
            has_real_roots = True
            if discriminant > 1e-8:
                steps.append("   因为 Δ > 0，所以方程有两个不相等的实数根。")
            elif abs(discriminant) <= 1e-8:
                steps.append("   因为 Δ = 0，所以方程有两个相等的实数根。")
            else:
                steps.append("   因为 Δ < 0，所以方程在实数范围内没有实数根（有虚根解）。")
                has_real_roots = False
            
            root_strs = []
            root_plot_pairs = []
            
            if roots:
                for r in roots:
                    math_root_str = self._format_root_to_math_str(r)
                    root_strs.append(math_root_str) 
                    
                    if hasattr(r, 'is_real') and r.is_real:
                        try:
                            root_plot_pairs.append((float(r.evalf()), math_root_str))
                        except Exception:
                            pass
            
            steps.append("2. 根据求根公式 x = [-b ± √Δ] / 2a 代入：")
            if len(root_strs) == 1:
                steps.append(f"   解得方程的根为：x₁ = x₂ = {root_strs[0]}")
            elif len(root_strs) == 2:
                if has_real_roots:
                    steps.append(f"   解得方程的实根为：x₁ = {root_strs[0]},  x₂ = {root_strs[1]}")
                else:
                    steps.append(f"   解得方程的虚根为：x₁ = {root_strs[0]},  x₂ = {root_strs[1]}")
            else:
                steps.append("   方程在当前数域无解。")

            v_x_sym = -b_sym / (2 * a_sym)
            v_y_sym = c_sym - (b_sym ** 2) / (4 * a_sym)

            vertex_x_str = self._format_value_smart(v_x_sym)
            vertex_y_str = self._format_value_smart(v_y_sym)
            vertex_label_str = f"({vertex_x_str}, {vertex_y_str})"

            steps.append("3. 抛物线顶点坐标计算：")
            steps.append(f"   横坐标 x = -b / 2a = -({self._format_value_smart(b_sym)}) / (2 × {self._format_value_smart(a_sym)}) = {vertex_x_str}")
            steps.append(f"   纵坐标 y = (4ac - b²) / 4a = {vertex_y_str}")
            steps.append(f"   由此得出顶点坐标为：{vertex_label_str}")

            plot_v_x = float(v_x_sym)
            plot_v_y = float(v_y_sym)
            
            important_x_coords = [plot_v_x, 0.0]
            important_y_coords = [plot_v_y, float(c)]
            
            if root_plot_pairs:
                for r_val, _ in root_plot_pairs:
                    important_x_coords.append(r_val)
                    important_y_coords.append(0.0)
            
            min_x, max_x = min(important_x_coords), max(important_x_coords)
            min_y, max_y = min(important_y_coords), max(important_y_coords)
            
            x_range = max_x - min_x
            y_range = max_y - min_y
            
            # 💥 优化点 1：加大纵横轴最大跨度的判定，同时调高缓冲区系数从 0.4 到 0.65，防止陡峭函数压底被切
            max_range = max(x_range, y_range)
            padding = max(4.0, max_range * 0.65)
            
            xmin, xmax = ((min_x + max_x) / 2) - padding, ((min_x + max_x) / 2) + padding
            ymin, ymax = ((min_y + max_y) / 2) - padding, ((min_y + max_y) / 2) + padding

            x_vals = np.linspace(xmin, xmax, 400)
            y_vals = a * x_vals**2 + b * x_vals + c
            
            fig, ax = plt.subplots(figsize=(8, 8))
            
            ax.set_xlim(xmin, xmax)
            ax.set_ylim(ymin, ymax)
            
            ax.set_aspect('equal', adjustable='box')

            # 绘制粉红色虚线对称轴
            ax.axvline(x=plot_v_x, color='#FF69B4', linestyle='--', lw=1.8, label=f'对称轴 x = {vertex_x_str}')

            ax.plot(x_vals, y_vals, 'b-', lw=2.5, label=f'y = {expr_str}')
            ax.plot(plot_v_x, plot_v_y, 'ro', markersize=8, label='顶点')
            
            # 智能文字偏移
            v_offset = (ymax - ymin) * 0.04 if a > 0 else -(ymax - ymin) * 0.04
            ax.text(plot_v_x, plot_v_y - v_offset, vertex_label_str, color='red', fontsize=10, ha='center', va='center', weight='bold')
            
            if root_plot_pairs:
                plot_xs = [p[0] for p in root_plot_pairs]
                ax.plot(plot_xs, [0]*len(plot_xs), 'go', markersize=8, label='根(X轴交点)')
                for r_val, r_str in root_plot_pairs:
                    r_offset = (ymax - ymin) * 0.04 if a > 0 else -(ymax - ymin) * 0.04
                    ax.text(r_val, r_offset, r_str, color='green', fontsize=10, ha='center', va='center', weight='bold')

            for spine in ['top', 'right', 'left', 'bottom']:
                ax.spines[spine].set_visible(False)
            
            ax.annotate('', xy=(xmax, 0), xytext=(xmin, 0), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.annotate('', xy=(0, ymax), xytext=(0, ymin), arrowprops=dict(arrowstyle="->", color="black", lw=1.2))

            ax.text(xmax - (xmax-xmin)*0.02, (ymax-ymin)*0.03 if ymax > 0 else -(ymax-ymin)*0.03, 'x', fontsize=12, fontstyle='italic', weight='bold', ha='right')
            ax.text((xmax-xmin)*0.02, ymax - (ymax-ymin)*0.03, 'y', fontsize=12, fontstyle='italic', weight='bold', va='top')
            
            if xmin < 0 < xmax and ymin < 0 < ymax:
                ax.text(- (xmax-xmin)*0.01, - (ymax-ymin)*0.02, 'O', fontsize=11, ha='right')

            ax.grid(True, linestyle='--', alpha=0.6)
            ax.set_title("二次函数自适应等比例图像", fontsize=14, pad=15)
            ax.legend(fontsize=11, loc='upper right')
            
            buf = BytesIO()
            plt.savefig(buf, format='svg', bbox_inches='tight')
            buf.seek(0)
            svg_string = buf.read().decode('utf-8')
            plt.close(fig) 
            
            return {
                "a": a, "b": b, "c": c,
                "discriminant": discriminant,
                "roots": root_strs,            
                "has_real_roots": has_real_roots, 
                "vertex": {"x_str": vertex_x_str, "y_str": vertex_y_str},
                "steps": steps,
                "plot_svg": svg_string
            }
            
        except Exception as e:
            import traceback
            print(traceback.format_exc())
            return {"error": f"系统内部计算错误: {str(e)}"}
        finally:
            # 成功与异常路径都必须释放 figure：pyplot 全局管理器会一直持有未关闭的 Figure
            if fig is not None:
                plt.close(fig)

