"""
矩阵与线性代数 — 公共工具函数
================================
提供矩阵/向量的文本解析、分数精确显示等公共能力，
供 la_basic / la_echelon / la_vectors / la_quadratic_form / la_space 各模块复用。
"""
import re
from sympy import Matrix, sympify

# 输入规模上限：防止粘贴超大矩阵/向量组拖垮单进程服务
MAX_MATRIX_CELLS = 100   # 矩阵元素总数上限
MAX_VECTOR_LEN = 20      # 单个向量分量上限
MAX_VECTORS = 10         # 向量组中向量个数上限


def parse_scalar(text):
    """解析标量文本为精确 SymPy 数（支持 2/3、0.5 等）"""
    text = str(text).strip()
    if text == "":
        raise ValueError("标量不能为空")
    return sympify(text, rational=True)


def parse_matrix(text):
    """
    解析矩阵文本为 SymPy Matrix。
    支持的行分隔符：分号 `;` 或换行；
    支持的列分隔符：逗号 `,` 或空白。
    示例：
        "1 2 3"          -> 1×3 行矩阵
        "1 2 3; 4 5 6"   -> 2×3 矩阵
    返回 SymPy Matrix。
    """
    text = str(text).strip()
    if not text:
        raise ValueError("矩阵数据不能为空")
    rows = re.split(r'[;\n]+', text)
    rows = [r.strip() for r in rows if r.strip()]
    data = []
    for r in rows:
        cells = re.split(r'[,\s]+', r.strip())
        cells = [c for c in cells if c]
        if not cells:
            continue
        data.append([sympify(c, rational=True) for c in cells])
    if not data:
        raise ValueError("矩阵数据不能为空")
    ncols = len(data[0])
    for i, row in enumerate(data):
        if len(row) != ncols:
            raise ValueError(f"矩阵第 {i+1} 行有 {len(row)} 个元素，与第 1 行的 {ncols} 个不一致")
    nrows = len(data)
    if nrows * ncols > MAX_MATRIX_CELLS:
        raise ValueError(f"矩阵过大：{nrows}×{ncols}，上限 {MAX_MATRIX_CELLS} 个元素")
    return Matrix(data)


def parse_vector(text):
    """解析向量文本（逗号、空格或分号分隔）为列向量 SymPy Matrix"""
    text = str(text).strip()
    if not text:
        raise ValueError("向量数据不能为空")
    cells = re.split(r'[,\s;]+', text)
    cells = [c for c in cells if c]
    if not cells:
        raise ValueError("向量数据不能为空")
    if len(cells) > MAX_VECTOR_LEN:
        raise ValueError(f"向量过长：{len(cells)} 个分量，上限 {MAX_VECTOR_LEN} 个")
    return Matrix([sympify(c, rational=True) for c in cells])


def parse_vectors(text):
    """解析向量组文本（分号或换行分隔多个向量，每个向量元素用空格/逗号分隔）
    返回 [列向量 Matrix, ...]"""
    parts = re.split(r'[;\n]+', str(text).strip())
    vecs = []
    for p in parts:
        p = p.strip()
        if p:
            vecs.append(parse_vector(p))
    if not vecs:
        raise ValueError("向量组不能为空")
    if len(vecs) > MAX_VECTORS:
        raise ValueError(f"向量组过大：{len(vecs)} 个向量，上限 {MAX_VECTORS} 个")
    return vecs


def fmt(x):
    """将 SymPy 数格式化为美观的分数/整数文本（精确显示，避免浮点小数）"""
    x = sympify(x)
    if x == 0:
        return "0"
    if x.is_Integer:
        return str(x)
    if x.is_Rational:
        return f"{x.p}/{x.q}"
    s = str(x)
    s = s.replace("sqrt", "√").replace("**", "^")
    s = s.replace("*I", "i").replace("I", "i")
    s = s.replace("tau", "t")
    s = re.sub(r"√\((\d+)\)", r"√\1", s)
    return s


def matrix_to_list(M):
    """SymPy Matrix -> 二维字符串列表（用于前端 HTML 表格展示）"""
    if M is None:
        return []
    return [[fmt(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]


def vector_to_list(v):
    """列向量 SymPy Matrix -> 一维字符串列表"""
    if v is None:
        return []
    return [fmt(v[i]) for i in range(v.rows)]
