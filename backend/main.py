"""
中学数学学习助手 — FastAPI 后端入口
========================================
采用模块化架构：
  - 每个数学模块对应一个 Python 文件（如 quadratic.py, circle.py）
  - 新增模块只需：
      1. 创建 Python 模块文件
      2. 在此文件中 import 并注册路由
      3. 在前端 js/modules/ 中创建对应的注册文件

启动方式：
  cd /home/gary/project/math_helper
  uvicorn backend.main:app --host 0.0.0.0 --port 8001 --reload
"""

import threading

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import os
import math

# =====================================================================
# 导入数学计算模块
# =====================================================================
from backend.quadratic import QuadraticModule       # 二次函数
from backend.circle import CircleModule             # 圆
from backend.inverse import InverseModule           # 反比例函数
from backend.trigonometric import TrigonometricModule  # 三角函数
from backend.exponential import ExponentialModule      # 指数函数
from backend.projection import ProjectionModule        # 投影与视图
from backend.la_basic import LinearAlgebraBasicModule             # 矩阵基本运算
from backend.la_echelon import LinearAlgebraEchelonModule         # 初等变换/秩/方程组
from backend.la_vectors import LinearAlgebraVectorsModule         # 向量组
from backend.la_quadratic_form import LinearAlgebraQuadraticFormModule  # 相似矩阵与二次型
from backend.la_space import LinearAlgebraSpaceModule             # 线性空间
from backend.algebra_expressions import AlgebraExpressionsModule   # 初中代数（整式/分式/二次根式）
from backend.equations import EquationsModule                     # 初中代数（方程与不等式）
from backend.linear_function import LinearFunctionModule           # 一次函数
from backend.coordinate import CoordinateModule                     # 平面直角坐标系
from backend.right_triangle import RightTriangleModule             # 锐角三角函数/解直角三角形
from backend.circle_calc import CircleCalcModule                   # 弧长/扇形/圆锥

# =====================================================================
# 绘图锁
# =====================================================================
# 六个几何模块内部用的是 matplotlib.pyplot 的全局状态（Gcf + current figure）：
# plt.subplots() 把新图设为 current，plt.savefig() 存的是「当前」那张。
# 端点改成普通 def 之后会在线程池里真正并发跑，多个线程同时进出就会串图
#（A 线程的响应里出现 B 线程的图，而且是合法 SVG，不会报错，只悄悄画错）。
# 因此出图路径必须串行。
# 这是「进程内」锁；要真正并行出图，用 uvicorn --workers N 起多进程，
# 每个进程各有自己的 pyplot 状态和这把锁。
_PLOT_LOCK = threading.Lock()

# 数值输入规模上限：拒绝 Infinity/NaN 与绝对值超限，避免绘图/计算崩溃
_NUM_LIMIT = 1e6


def _require_finite(*vals, label="参数"):
    """统一拒绝非有限数值与绝对值超限的输入，返回 400。"""
    if not all(isinstance(v, (int, float)) and math.isfinite(v) for v in vals):
        raise HTTPException(status_code=400, detail=f"{label}必须是有限数值")
    if not all(abs(v) <= _NUM_LIMIT for v in vals):
        raise HTTPException(status_code=400, detail=f"{label}的绝对值不能超过 {_NUM_LIMIT:g}")


def _result_or_400(result):
    """模块返回 {"error": ...} 时统一转成 400（用户输入问题）。"""
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# =====================================================================
# 初始化 FastAPI
# =====================================================================
app = FastAPI(title="中学数学学习助手")

# 配置 CORS — 允许局域网内的任何客户端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================================================
# 路径设置
# =====================================================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

# =====================================================================
# 静态文件托管 — 所有 CSS、JS 等静态资源通过 /static/ 路径访问
# 例如: /static/css/main.css、/static/js/app.js
# =====================================================================
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

# =====================================================================
# 实例化数学计算模块
# =====================================================================
quadratic_module = QuadraticModule()
circle_module = CircleModule()
inverse_module = InverseModule()
trigonometric_module = TrigonometricModule()
exponential_module = ExponentialModule()
projection_module = ProjectionModule()
la_basic_module = LinearAlgebraBasicModule()
la_echelon_module = LinearAlgebraEchelonModule()
la_vectors_module = LinearAlgebraVectorsModule()
la_quadratic_form_module = LinearAlgebraQuadraticFormModule()
la_space_module = LinearAlgebraSpaceModule()
algebra_expressions_module = AlgebraExpressionsModule()
equations_module = EquationsModule()
linear_function_module = LinearFunctionModule()
coordinate_module = CoordinateModule()
right_triangle_module = RightTriangleModule()
circle_calc_module = CircleCalcModule()


# =====================================================================
# 🧭 根路由 — 返回前端的 index.html
# =====================================================================
@app.get("/")
def read_index():
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"error": f"未找到前端文件: {index_path}"}


# =====================================================================
# 🏥 系统健康检查
# =====================================================================
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "modules": ["quadratic", "circle", "inverse", "trigonometric", "exponential", "projection",
                    "polynomial", "rational", "radical",
                    "linear_equation", "linear_system2", "linear_inequality",
                    "linear_function", "coordinate", "right_triangle", "circle_calc",
                    "matrix_add", "matrix_scalar_mul", "matrix_mul", "matrix_inverse",
                    "elementary_transform", "matrix_rank", "linear_system",
                    "linear_combination", "linear_dependence", "vector_rank", "vector_space",
                    "inner_product", "eigen", "similarity", "quadratic_form_standardize", "positive_definite",
                    "basis_coordinates", "change_of_basis", "linear_transform"]
    }


# =====================================================================
# 📐 模块一：一元二次方程 / 二次函数
# =====================================================================
class QuadraticRequest(BaseModel):
    a: float = Field(..., description="二次项系数，不能为 0")
    b: float = Field(..., description="一次项系数")
    c: float = Field(..., description="常数项")

@app.post("/api/geo/quadratic")
@app.post("/api/quadratic")
def process_quadratic(req: QuadraticRequest):
    """接收 a, b, c，返回解题步骤和 SVG 图像"""
    _require_finite(req.a, req.b, req.c, label="系数 a、b、c")
    if abs(req.a) < 1e-8:
        raise HTTPException(status_code=400, detail="系数 a 不能为 0，否则不是二次方程/函数")
    with _PLOT_LOCK:
        result = quadratic_module.solve_and_plot(req.a, req.b, req.c)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# =====================================================================
# 🧊 模块六：投影与视图
# =====================================================================
class ProjectionRequest(BaseModel):
    shape: str = Field(default="cube", description="立体图形类型: cube/cylinder/cone/sphere/tetrahedron")

@app.post("/api/geo/projection")
@app.post("/api/projection")
def process_projection(req: ProjectionRequest):
    """选择立体图形，返回三视图、核心描述和 SVG 图像"""
    with _PLOT_LOCK:
        result = projection_module.calculate_and_plot(req.shape)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# =====================================================================
# 📈 模块五：指数函数
# =====================================================================
class ExponentialRequest(BaseModel):
    a: float = Field(..., description="底数 a，必须大于 0 且不等于 1")
    b: float = Field(default=1.0, description="系数 b，必须大于 0")

@app.post("/api/geo/exponential")
@app.post("/api/exponential")
def process_exponential(req: ExponentialRequest):
    """接收底数 a 和系数 b，返回解析式、步骤和 SVG 图像"""
    _require_finite(req.a, req.b, label="底数 a、系数 b")
    with _PLOT_LOCK:
        result = exponential_module.calculate_and_plot(req.a, req.b)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# =====================================================================
# 🔵 模块二：圆的几何模块
# =====================================================================
class CircleRequest(BaseModel):
    x0: float = Field(..., description="圆心的横坐标 X₀")
    y0: float = Field(..., description="圆心的纵坐标 Y₀")
    r: float = Field(..., description="圆的半径 r，必须大于 0")

@app.post("/api/geo/circle")
@app.post("/api/circle")
def process_circle(req: CircleRequest):
    """接收圆心坐标和半径，返回方程、步骤和 SVG 图像"""
    _require_finite(req.x0, req.y0, req.r, label="圆心坐标 x0、y0 与半径 r")
    if req.r <= 0:
        raise HTTPException(status_code=400, detail="圆的半径 r 必须大于 0")
    with _PLOT_LOCK:
        result = circle_module.calculate_and_plot(req.x0, req.y0, req.r)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# =====================================================================
# 🔹 模块三：反比例函数模块
# =====================================================================
class InverseRequest(BaseModel):
    k: float = Field(..., description="比例系数 k，不能为 0")

@app.post("/api/geo/inverse")
@app.post("/api/inverse")
def process_inverse(req: InverseRequest):
    """接收比例系数 k，返回解析式和 SVG 图像"""
    _require_finite(req.k, label="比例系数 k")
    if abs(req.k) < 1e-8:
        raise HTTPException(status_code=400, detail="比例系数 k 不能为 0")
    with _PLOT_LOCK:
        result = inverse_module.calculate_and_plot(req.k)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# =====================================================================
# 📊 模块四：三角函数
# =====================================================================
class TrigonometricRequest(BaseModel):
    func: str = Field(default="sin", description="函数类型: sin/cos/tan")
    A: float = Field(default=1.0, description="振幅")
    omega: float = Field(default=1.0, description="角频率")
    phi: float = Field(default=0.0, description="初相")

@app.post("/api/geo/trigonometric")
@app.post("/api/trigonometric")
def process_trigonometric(req: TrigonometricRequest):
    _require_finite(req.A, req.omega, req.phi, label="振幅 A、角频率 ω、初相 φ")
    if req.A <= 0 or req.omega <= 0:
        raise HTTPException(status_code=400, detail="振幅和角频率必须大于 0")
    with _PLOT_LOCK:
        result = trigonometric_module.calculate_and_plot(
            req.func, req.A, req.omega, req.phi
        )
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# =====================================================================
# 🧮 初中代数（一）— 整式、分式、二次根式
# =====================================================================
class PolynomialRequest(BaseModel):
    expr: str = Field(..., description="整式表达式")
    mode: str = Field(default="factor", description="factor / expand")

class RationalRequest(BaseModel):
    expr: str = Field(..., description="分式或分式方程")
    mode: str = Field(default="simplify", description="simplify / solve")

class RadicalRequest(BaseModel):
    expr: str = Field(..., description="二次根式")
    mode: str = Field(default="simplify", description="simplify / rationalize")


@app.post("/api/polynomial")
def process_polynomial(req: PolynomialRequest):
    return _result_or_400(algebra_expressions_module.polynomial(req.expr, req.mode))

@app.post("/api/rational")
def process_rational(req: RationalRequest):
    return _result_or_400(algebra_expressions_module.rational(req.expr, req.mode))

@app.post("/api/radical")
def process_radical(req: RadicalRequest):
    return _result_or_400(algebra_expressions_module.radical(req.expr, req.mode))


# =====================================================================
# 🧮 初中代数（二）— 方程与不等式
# =====================================================================
class LinearEquationRequest(BaseModel):
    equation: str = Field(..., description="一元一次方程")

class LinearSystem2Request(BaseModel):
    eq1: str = Field(..., description="方程①")
    eq2: str = Field(..., description="方程②")

class LinearInequalityRequest(BaseModel):
    ineq1: str = Field(..., description="不等式①")
    ineq2: str = Field(default="", description="不等式②（可留空）")


@app.post("/api/linear_equation")
def process_linear_equation(req: LinearEquationRequest):
    return _result_or_400(equations_module.linear_equation(req.equation))

@app.post("/api/linear_system2")
def process_linear_system2(req: LinearSystem2Request):
    return _result_or_400(equations_module.linear_system2(req.eq1, req.eq2))

@app.post("/api/linear_inequality")
def process_linear_inequality(req: LinearInequalityRequest):
    with _PLOT_LOCK:
        return _result_or_400(equations_module.linear_inequality(req.ineq1, req.ineq2))


# =====================================================================
# 🧮 初中函数与几何（一）— 一次函数/坐标系/锐角三角函数/圆的计算
# =====================================================================
class LinearFunctionRequest(BaseModel):
    k: float = Field(..., description="斜率")
    b: float = Field(default=0.0, description="截距")

class CoordinateRequest(BaseModel):
    x: float = Field(..., description="横坐标")
    y: float = Field(..., description="纵坐标")

class RightTriangleRequest(BaseModel):
    mode: str = Field(default="values", description="values / solve")
    angle: float = Field(default=30.0, description="锐角（度）")
    a: float = Field(default=3.0, description="直角边 a")
    b: float = Field(default=4.0, description="直角边 b")

class CircleCalcRequest(BaseModel):
    r: float = Field(..., description="半径")
    n: float = Field(..., description="圆心角（度）")
    l: float = Field(default=0.0, description="圆锥母线（可留空）")


@app.post("/api/linear_function")
def process_linear_function(req: LinearFunctionRequest):
    _require_finite(req.k, req.b, label="斜率 k、截距 b")
    with _PLOT_LOCK:
        return _result_or_400(linear_function_module.calculate_and_plot(req.k, req.b))

@app.post("/api/coordinate")
def process_coordinate(req: CoordinateRequest):
    _require_finite(req.x, req.y, label="横纵坐标")
    with _PLOT_LOCK:
        return _result_or_400(coordinate_module.analyze(req.x, req.y))

@app.post("/api/right_triangle")
def process_right_triangle(req: RightTriangleRequest):
    _require_finite(req.angle, req.a, req.b, label="角度与直角边")
    with _PLOT_LOCK:
        return _result_or_400(right_triangle_module.calculate(req.mode, req.angle, req.a, req.b))

@app.post("/api/circle_calc")
def process_circle_calc(req: CircleCalcRequest):
    _require_finite(req.r, req.n, req.l, label="半径、圆心角、母线")
    with _PLOT_LOCK:
        return _result_or_400(circle_calc_module.calculate(req.r, req.n, req.l))


# =====================================================================
# 🧮 矩阵与线性代数 — 请求模型
# =====================================================================
class MatrixTextRequest(BaseModel):
    matrix: str = Field(..., description="矩阵文本")

class TwoMatrixRequest(BaseModel):
    A: str = Field(..., description="矩阵 A")
    B: str = Field(..., description="矩阵 B")

class MatrixScalarRequest(BaseModel):
    A: str = Field(..., description="矩阵 A")
    k: str = Field(..., description="标量 k")

class MatrixVectorRequest(BaseModel):
    A: str = Field(..., description="矩阵 A")
    b: str = Field(..., description="向量 b")

class VectorsRequest(BaseModel):
    vectors: str = Field(..., description="向量组")

class VectorsTargetRequest(BaseModel):
    vectors: str = Field(..., description="向量组")
    target: str = Field(default="", description="目标向量")

class TwoVectorsRequest(BaseModel):
    u: str = Field(..., description="向量 u")
    v: str = Field(..., description="向量 v")

class TwoVectorsetsRequest(BaseModel):
    basis1: str = Field(..., description="基(Ⅰ)")
    basis2: str = Field(..., description="基(Ⅱ)")


def _la_result(result):
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# =====================================================================
# 🧮 4.1 矩阵的基本运算
# =====================================================================
@app.post("/api/la/matrix_add")
def process_matrix_add(req: TwoMatrixRequest):
    return _la_result(la_basic_module.matrix_add(req.A, req.B))

@app.post("/api/la/matrix_scalar_mul")
def process_matrix_scalar_mul(req: MatrixScalarRequest):
    return _la_result(la_basic_module.matrix_scalar_mul(req.A, req.k))

@app.post("/api/la/matrix_mul")
def process_matrix_mul(req: TwoMatrixRequest):
    return _la_result(la_basic_module.matrix_mul(req.A, req.B))

@app.post("/api/la/matrix_inverse")
def process_matrix_inverse(req: MatrixTextRequest):
    return _la_result(la_basic_module.matrix_inverse(req.matrix))


# =====================================================================
# 🧮 4.2 初等变换、秩与线性方程组
# =====================================================================
@app.post("/api/la/elementary_transform")
def process_elementary_transform(req: MatrixTextRequest):
    return _la_result(la_echelon_module.elementary_transform(req.matrix))

@app.post("/api/la/matrix_rank")
def process_matrix_rank(req: MatrixTextRequest):
    return _la_result(la_echelon_module.matrix_rank(req.matrix))

@app.post("/api/la/linear_system")
def process_linear_system(req: MatrixVectorRequest):
    return _la_result(la_echelon_module.linear_system(req.A, req.b))


# =====================================================================
# 🧮 4.3 向量组计算
# =====================================================================
@app.post("/api/la/linear_combination")
def process_linear_combination(req: VectorsTargetRequest):
    return _la_result(la_vectors_module.linear_combination(req.vectors, req.target))

@app.post("/api/la/linear_dependence")
def process_linear_dependence(req: VectorsRequest):
    return _la_result(la_vectors_module.linear_dependence(req.vectors))

@app.post("/api/la/vector_rank")
def process_vector_rank(req: VectorsRequest):
    return _la_result(la_vectors_module.vector_rank(req.vectors))

@app.post("/api/la/vector_space")
def process_vector_space(req: VectorsRequest):
    return _la_result(la_vectors_module.vector_space(req.vectors))


# =====================================================================
# 🧮 4.4 相似矩阵与二次型
# =====================================================================
@app.post("/api/la/inner_product")
def process_inner_product(req: TwoVectorsRequest):
    return _la_result(la_quadratic_form_module.inner_product(req.u, req.v))

@app.post("/api/la/eigen")
def process_eigen(req: MatrixTextRequest):
    return _la_result(la_quadratic_form_module.eigen(req.matrix))

@app.post("/api/la/similarity")
def process_similarity(req: MatrixTextRequest):
    return _la_result(la_quadratic_form_module.similarity(req.matrix))

@app.post("/api/la/quadratic_form_standardize")
def process_quadratic_form_standardize(req: MatrixTextRequest):
    return _la_result(la_quadratic_form_module.quadratic_form_standardize(req.matrix))

@app.post("/api/la/positive_definite")
def process_positive_definite(req: MatrixTextRequest):
    return _la_result(la_quadratic_form_module.positive_definite(req.matrix))


# =====================================================================
# 🧮 4.5 线性空间
# =====================================================================
@app.post("/api/la/basis_coordinates")
def process_basis_coordinates(req: VectorsTargetRequest):
    return _la_result(la_space_module.basis_coordinates(req.vectors, req.target))

@app.post("/api/la/change_of_basis")
def process_change_of_basis(req: TwoVectorsetsRequest):
    return _la_result(la_space_module.change_of_basis(req.basis1, req.basis2))

@app.post("/api/la/linear_transform")
def process_linear_transform(req: MatrixTextRequest):
    return _la_result(la_space_module.linear_transform(req.matrix))