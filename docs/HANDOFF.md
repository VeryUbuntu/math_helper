# 交接记录 — 供下次会话直接续接

> 最后更新：2026-12-02
> 下次进入 `/home/gary/project/math_helper` 后，先读本文件即可恢复上下文。

---

## 0. 一句话

中学数学学习助手：FastAPI + 原生 HTML/CSS/JS 前端 + SymPy 精确计算 + matplotlib 后端渲染 SVG。
无打包器、无数据库、单进程；每个功能模块 = 后端一个类方法 + 前端一次 `MathModules.register()`。

---

## 1. 今天（2026-12-02）已完成的工作

### 1.1 修复的缺陷（commit `9d92449` 及之前）
- 输入规模上限：`la_utils.py` 加 `MAX_MATRIX_CELLS / MAX_VECTOR_LEN / MAX_VECTORS`
- `main.py` 加 `_require_finite()`：拒绝 Infinity/NaN、绝对值 > 1e6
- 错误状态码统一：几何模块的模块错误统一 400；`inverse` 补 error 检查
- `_lagrange_reduce` 零主元除零修复（改用带参数 t 的替换）
- `change_of_basis` 非方阵校验
- CORS `allow_credentials=False`
- 前端：`parseFraction` 暴露、`optional` 字段校验、三角函数分数输入、基与坐标 target 可留空
- 步骤编号修正（`la_vectors.linear_dependence`）

### 1.2 新增 10 个初中模块（都在「解析几何与函数」一级学科下）

| 模块 | 路由 | 后端文件 | 前端文件 |
|---|---|---|---|
| 整式与因式分解 | `/api/polynomial` | `backend/algebra_expressions.py` | `frontend/js/modules/algebra_expressions.js` |
| 分式与分式方程 | `/api/rational` | 同上 | 同上 |
| 二次根式 | `/api/radical` | 同上 | 同上 |
| 一元一次方程 | `/api/linear_equation` | `backend/equations.py` | `frontend/js/modules/equations.js` |
| 二元一次方程组 | `/api/linear_system2` | 同上 | 同上 |
| 一元一次不等式（组） | `/api/linear_inequality` | 同上 | 同上 |
| 一次函数 | `/api/linear_function` | `backend/linear_function.py` | `frontend/js/modules/junior_geometry.js` |
| 平面直角坐标系 | `/api/coordinate` | `backend/coordinate.py` | 同上 |
| 锐角三角函数 | `/api/right_triangle` | `backend/right_triangle.py` | 同上 |
| 弧长与扇形 | `/api/circle_calc` | `backend/circle_calc.py` | 同上 |

### 1.3 学习区内容
为以上 10 个模块补齐「深度研讨 / 进阶学习 / 高级思维扩展」学习卡片（commit `f637a7b`）。

---

## 2. 运行与验证

```bash
cd /home/gary/project/math_helper

# 启动（当前已在 8001 端口运行，无 --reload，改后端需手动重启）
setsid .venv/bin/uvicorn backend.main:app \
  --host 0.0.0.0 --port 8001 \
  > ~/.local/state/math_helper/uvicorn.log 2>&1 < /dev/null &

# 模块级断言（不需要服务）
.venv/bin/python scripts/verify_module.py

# HTTP 契约回归（需要服务在跑）
bash scripts/verify.sh
```

---

## 3. 当前状态

- 分支 `master`，工作树 clean
- 最新 commit：`f637a7b`
- 模块总数：**35 个**（`/health` 的 modules 列表）
- 服务运行中：8001 端口
- 改后端代码后要重启；改前端静态文件（HTML/CSS/JS）刷新页面即可

---

## 4. 继续的方向（尚未做，按优先级）

1. **补 verify.sh 的 HTTP 回归用例**：目前 10 个新模块没有固化进 `scripts/verify.sh`
2. **微积分**：`calculus` 还是占位学科，可做导数、极限、定积分（SymPy `diff/limit/integrate` 现成）
3. **概率与统计**：排列组合、古典概型、统计量、二项/正态分布
4. **高中主干**：数列、圆锥曲线、解三角形、复数、不等式
5. **技术债**：抽 `plot_utils.py` 去重、路由收口 `/api/geo/*`、`/health` 清单由注册表生成、补 `tests/` 与 README、CI

---

## 5. 关键约定（继续开发时务必遵守）

### 后端
- 新模块类放在 `backend/<name>.py`，返回 dict；错误统一返回 `{"error": "..."}`
- `main.py` 路由用 `_result_or_400(result)` 转 400；有绘图的用 `with _PLOT_LOCK:` 包裹
- 数值入参记得 `_require_finite(...)`
- 表达式解析统一用 `backend/algebra_utils.py` 的 `parse_expr / fmt_expr / setup_axes / fig_to_svg`
- matplotlib 必须 `finally: plt.close(fig)`

### 前端
- `frontend/js/modules/xxx.js` 里 `MathModules.register({...})`
- 纯文本结果返回 `result_text`（`app.js` 已支持渲染）
- 文本表达式输入用 `inputsAsStrings: true` + 自定义 `validateInput`
- 可留空字段加 `optional: true`
- 分数输入用 `MathModules.parseFraction(...)`
- 新模块记得在 `frontend/index.html` 加 `<script>` 标签

### 注册三步
1. `backend/main.py`：import + 实例 + Request 模型 + 路由 + `/health` modules 列表
2. `frontend/js/modules/`：注册文件
3. `frontend/index.html`：加 script 标签
