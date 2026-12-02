"""
初中代数 — 公共工具函数
======================
供 algebra_expressions / equations / linear_function / coordinate /
right_triangle / circle_calc 等模块复用：表达式归一化、解析、格式化、坐标轴绘制。
"""
import re
from io import BytesIO
from sympy.parsing.sympy_parser import (
    parse_expr as sympy_parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)

# 支持省略乘号与 ^ 次方：2x -> 2*x、(x+1)(x-1) -> (x+1)*(x-1)、x^2 -> x**2
_TRANSFORMATIONS = standard_transformations + (convert_xor, implicit_multiplication_application)


def normalize_expr(text):
    """把用户输入归一化成 SymPy 可解析的字符串。"""
    s = str(text).strip()
    s = (s.replace("＞", ">").replace("＜", "<")
          .replace("≥", ">=").replace("≤", "<=")
          .replace("＝", "=").replace("×", "*")
          .replace("÷", "/")
          .replace("²", "^2").replace("³", "^3"))
    s = re.sub(r"√\(([^)]*)\)", r"sqrt(\1)", s)      # √(x) -> sqrt(x)
    s = re.sub(r"√(\d+(?:\.\d+)?)", r"sqrt(\1)", s)  # √12 -> sqrt(12)
    return s


def parse_expr(text):
    """解析表达式文本为 SymPy 对象。"""
    s = normalize_expr(text)
    if not s:
        raise ValueError("表达式不能为空")
    return sympy_parse_expr(s, transformations=_TRANSFORMATIONS)


def fmt_expr(e):
    """把 SymPy 表达式格式化为中学生习惯的文本。"""
    s = str(e)
    s = s.replace("sqrt", "√").replace("**", "^").replace("*", "")
    s = s.replace("I", "i").replace("pi", "π")
    s = re.sub(r"√\((\d+)\)", r"√\1", s)  # √(3) -> √3
    return s


def setup_axes(ax, xmin, xmax, ymin, ymax):
    """绘制直角坐标轴（隐藏边框、箭头、x/y/O 标注）。"""
    for spine in ["top", "right", "left", "bottom"]:
        ax.spines[spine].set_visible(False)
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.annotate("", xy=(xmax, 0), xytext=(xmin, 0),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
    ax.annotate("", xy=(0, ymax), xytext=(0, ymin),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
    dx, dy = xmax - xmin, ymax - ymin
    ax.text(xmax - dx * 0.02, dy * 0.03 if ymax > 0 else -dy * 0.03,
            "x", fontsize=12, fontstyle="italic", weight="bold", ha="right")
    ax.text(dx * 0.02, ymax - dy * 0.03,
            "y", fontsize=12, fontstyle="italic", weight="bold", va="top")
    if xmin < 0 < xmax and ymin < 0 < ymax:
        ax.text(-dx * 0.01, -dy * 0.02, "O", fontsize=11, ha="right")
    ax.grid(True, linestyle="--", alpha=0.6)


def fig_to_svg(fig):
    """把 Figure 保存为 SVG 字符串。"""
    buf = BytesIO()
    fig.savefig(buf, format="svg", bbox_inches="tight")
    buf.seek(0)
    return buf.read().decode("utf-8")
