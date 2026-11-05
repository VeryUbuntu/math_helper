"""
三角函数模块 — 正弦、余弦、正切函数图像绘制与计算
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


class TrigonometricModule:
    def __init__(self):
        pass

    def _format_value_smart(self, val) -> str:
        """格式化数值显示"""
        if abs(val) < 1e-10:
            return "0"
        if abs(val - math.pi) < 1e-10:
            return "π"
        if abs(val + math.pi) < 1e-10:
            return "-π"
        if abs(val - math.pi / 2) < 1e-10:
            return "π/2"
        if abs(val + math.pi / 2) < 1e-10:
            return "-π/2"
        if abs(val - 2 * math.pi) < 1e-10:
            return "2π"
        # 尝试用分数表示 π 的倍数
        pi_mult = val / math.pi
        if abs(pi_mult - round(pi_mult)) < 0.001:
            n = round(pi_mult)
            if n == 1:
                return "π"
            elif n == -1:
                return "-π"
            else:
                return f"{n}π"
        # 检查是否接近常见分数（支持更丰富的分母）
        for num in range(1, 13):
            for den in [2, 3, 4, 6, 8, 12]:
                if abs(pi_mult - num / den) < 0.001:
                    if num == 1:
                        return f"π/{den}"
                    else:
                        return f"{num}π/{den}"
        # 纯小数
        return f"{round(val, 4)}"

    def calculate_and_plot(self, func: str, A: float, omega: float, phi: float) -> Dict:
        fig = None
        try:
            if A <= 0:
                return {"error": "振幅 A 必须大于 0"}
            if omega <= 0:
                return {"error": "角频率 ω 必须大于 0"}

            func = func.strip().lower()
            if func not in ('sin', 'cos', 'tan'):
                return {"error": "函数类型必须是 sin、cos 或 tan"}

            # 生成函数名称文本
            func_label_map = {'sin': 'sin', 'cos': 'cos', 'tan': 'tan'}
            func_label = func_label_map[func]

            # 构建解析式文本
            A_str = "" if abs(A - 1.0) < 1e-8 else f"{int(A) if A.is_integer() else A}"
            omega_str = "" if abs(omega - 1.0) < 1e-8 else f"{int(omega) if omega.is_integer() else omega}"
            
            if abs(phi) < 1e-8:
                phase_str = ""
            elif phi > 0:
                phase_str = f" + {self._format_value_smart(phi)}"
            else:
                phase_str = f" - {self._format_value_smart(abs(phi))}"

            if func == 'tan':
                eq_str = f"y = {A_str}{func_label}({omega_str}x{phase_str})"
            else:
                eq_str = f"y = {A_str}{func_label}({omega_str}x{phase_str})"

            # 核心指标
            period = 2 * math.pi / omega
            amplitude = A

            # 视窗范围：绘制 2 个周期
            window_start = -period
            window_end = period * 2
            if abs(phi) > 0:
                window_start = -period - abs(phi) / omega
                window_end = period * 2 + abs(phi) / omega

            x_vals = np.linspace(window_start, window_end, 800)

            if func == 'sin':
                y_vals = A * np.sin(omega * x_vals + phi)
                color = '#E53E3E'
            elif func == 'cos':
                y_vals = A * np.cos(omega * x_vals + phi)
                color = '#3182CE'
            else:  # tan
                y_vals = A * np.tan(omega * x_vals + phi)
                color = '#38A169'

            # 计算关键点
            key_points = []
            if func in ('sin', 'cos'):
                # 在一个周期内取 5 个关键点
                T = period
                for i in range(5):
                    x_key = -phi / omega + i * T / 4
                    if func == 'sin':
                        y_key = A * np.sin(omega * x_key + phi)
                    else:
                        y_key = A * np.cos(omega * x_key + phi)
                    key_points.append((float(x_key), float(y_key)))

            # 生成步骤
            steps = [
                f"输入参数：函数 {func_label}，振幅 A = {A}，角频率 ω = {omega}，初相 φ = {self._format_value_smart(phi)}",
                f"1. 函数解析式：{eq_str}",
                f"2. 周期 T = 2π / ω = 2π / {omega} = {self._format_value_smart(period)} ≈ {round(period, 4)}",
                f"3. 振幅 A = {amplitude}",
                f"4. 频率 f = 1 / T ≈ {round(1 / period, 4)} Hz"
            ]

            if func in ('sin', 'cos'):
                steps.append(f"5. 五点作图法关键点坐标（一个周期内）：")
                for i, (xk, yk) in enumerate(key_points):
                    label = ["起点", "峰点", "中点", "谷点", "终点"][i]
                    steps.append(f"   {label}: ({self._format_value_smart(xk)}, {self._format_value_smart(yk)})")
                steps.append(f"6. 值域：[{-amplitude}, {amplitude}]")
                if func == 'sin':
                    steps.append(f"7. 奇偶性：正弦函数是奇函数，关于原点对称")
                else:
                    steps.append(f"7. 奇偶性：余弦函数是偶函数，关于 y 轴对称")
            else:
                steps.append("5. 正切函数有渐近线：x = π/(2ω) + kπ/ω (k 为整数)")
                steps.append("6. 值域：(-∞, +∞)，在每个开区间内单调递增")
                steps.append("7. 奇偶性：正切函数是奇函数，关于原点对称")

            # 绘图
            fig, ax = plt.subplots(figsize=(10, 7))

            # 自适应视窗
            y_vals_clean = y_vals[np.isfinite(y_vals)]
            if len(y_vals_clean) > 0:
                y_min = np.min(y_vals_clean)
                y_max = np.max(y_vals_clean)
                y_range = max(abs(y_max - y_min), amplitude * 3, 2.0)
                y_center = (y_max + y_min) / 2
            else:
                y_range = 4.0
                y_center = 0

            x_padding = period * 0.3
            y_padding = y_range * 0.2

            xmin, xmax = window_start - x_padding, window_end + x_padding
            ymin, ymax = y_center - y_range / 2 - y_padding, y_center + y_range / 2 + y_padding

            ax.set_xlim(xmin, xmax)
            ax.set_ylim(ymin, ymax)

            # 绘制参考线（x 轴和 y 轴）
            ax.axhline(y=0, color='gray', linestyle='-', lw=1.0, alpha=0.5)
            ax.axvline(x=0, color='gray', linestyle='-', lw=1.0, alpha=0.5)

            # 绘制正切函数的渐近线
            if func == 'tan':
                # 在视窗范围内绘制渐近线
                k_start = math.ceil((xmin * omega + phi - math.pi / 2) / math.pi)
                k_end = math.floor((xmax * omega + phi - math.pi / 2) / math.pi)
                for k in range(k_start, k_end + 1):
                    asym_x = (math.pi / 2 + k * math.pi - phi) / omega
                    if xmin < asym_x < xmax:
                        ax.axvline(x=asym_x, color='red', linestyle='--', lw=1.0, alpha=0.4)

                # 正切函数需要分段绘制
                k_start_plot = math.ceil((xmin * omega + phi - math.pi / 2) / math.pi)
                k_end_plot = math.floor((xmax * omega + phi - math.pi / 2) / math.pi)
                for k in range(k_start_plot, k_end_plot + 1):
                    x_left = (math.pi / 2 + k * math.pi - phi) / omega + 0.01
                    x_right = (math.pi / 2 + k * math.pi - phi) / omega + math.pi / omega - 0.01
                    x_left = max(x_left, xmin)
                    x_right = min(x_right, xmax)
                    if x_left < x_right:
                        x_seg = np.linspace(x_left, x_right, 200)
                        y_seg = A * np.tan(omega * x_seg + phi)
                        ax.plot(x_seg, y_seg, color=color, lw=2.5)
            else:
                ax.plot(x_vals, y_vals, color=color, lw=2.5, label=f'y = {eq_str}')

            # 标记关键点
            if func in ('sin', 'cos'):
                for xk, yk in key_points:
                    if xmin < xk < xmax:
                        ax.plot(xk, yk, 'ro', markersize=6)
                        ax.text(xk, yk + y_range * 0.03, f'({self._format_value_smart(xk)}, {round(yk, 2)})',
                                color='red', fontsize=8, ha='center')

            # 标记周期
            x_start = -phi / omega
            x_end = x_start + period
            if xmin < x_start < xmax and xmin < x_end < xmax:
                ax.annotate('', xy=(x_end, ymin + y_range * 0.05),
                            xytext=(x_start, ymin + y_range * 0.05),
                            arrowprops=dict(arrowstyle='<->', color='purple', lw=1.5))
                ax.text((x_start + x_end) / 2, ymin + y_range * 0.08,
                        f'T={self._format_value_smart(period)}', color='purple',
                        fontsize=10, ha='center', weight='bold')

            # 坐标轴美化
            for spine in ['top', 'right', 'left', 'bottom']:
                ax.spines[spine].set_visible(False)

            ax.annotate('', xy=(xmax, 0), xytext=(xmin, 0),
                        arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.annotate('', xy=(0, ymax), xytext=(0, ymin),
                        arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.text(xmax - (xmax - xmin) * 0.02, (ymax - ymin) * 0.03 if ymax > 0 else -(ymax - ymin) * 0.03,
                    'x', fontsize=12, fontstyle='italic', weight='bold', ha='right')
            ax.text((xmax - xmin) * 0.02, ymax - (ymax - ymin) * 0.03,
                    'y', fontsize=12, fontstyle='italic', weight='bold', va='top')

            if xmin < 0 < xmax and ymin < 0 < ymax:
                ax.text(-(xmax - xmin) * 0.01, -(ymax - ymin) * 0.02, 'O', fontsize=11, ha='right')

            ax.grid(True, linestyle='--', alpha=0.4)
            func_names = {'sin': '正弦', 'cos': '余弦', 'tan': '正切'}
            ax.set_title(f"{func_names[func]}函数图像  y = {A_str}{func_label}({omega_str}x{phase_str})",
                         fontsize=14, pad=15)
            if func in ('sin', 'cos'):
                ax.legend(fontsize=11, loc='upper right')

            buf = BytesIO()
            plt.savefig(buf, format='svg', bbox_inches='tight')
            buf.seek(0)
            svg_string = buf.read().decode('utf-8')
            plt.close(fig)

            return {
                "equation": eq_str,
                "period": self._format_value_smart(period),
                "amplitude": str(amplitude),
                "function_type": func,
                "steps": steps,
                "plot_svg": svg_string
            }

        except Exception as e:
            import traceback
            print(traceback.format_exc())
            return {"error": f"三角函数模块内部错误: {str(e)}"}
        finally:
            # 成功与异常路径都必须释放 figure：pyplot 全局管理器会一直持有未关闭的 Figure
            if fig is not None:
                plt.close(fig)
