# ARCHITECTURE — math_helper 架构说明

> 版本 v1 · 2026-11-05 · 基线 commit `bb60804`（master）
> 本文基于逐文件通读 + `.venv` 内只读导入实测（`import backend.main` 后枚举 `app.routes`，未启动服务、未跑接口）。
> 只写"是什么、怎么连"，问题清单在 `STATUS.md`，待办在 `TASKS.md`。

---

## 0. 一句话

FastAPI 单进程 + 无打包器的原生前端。每个数学模块 = 后端一个类 + 前端一次 `register()`；
图形由 matplotlib 在**后端**渲染成 SVG 字符串内联返回，前端只负责插入 DOM。

---

## 1. 技术栈（实测版本）

| 层 | 技术 | 版本 | 备注 |
|---|---|---|---|
| Web 框架 | FastAPI | 0.162.0 | 全部端点 `async def`，内部调用同步阻塞代码 |
| ASGI | uvicorn[standard] | 已装 | 无 systemd 单元，当前无进程 |
| 符号计算 | SymPy | 1.14.0 | 精确有理数，`Matrix` 为主 |
| 绘图 | matplotlib | 3.10.9 | 后端 `Agg`，`savefig(format='svg')` |
| 数值 | numpy | 2.2.6 | 采样画曲线 |
| 校验 | pydantic | 2.14.2 | 每个端点一个 `BaseModel` |
| 运行解释器 | CPython | 3.10.12 | `./.venv`（3.10），旧的 3.12 环境已改名 `.venv-py312.bak` |
| 前端 | 原生 HTML/CSS/JS | — | 无构建、无框架、无 npm；MathJax 走 CDN |
| 数学排版 | MathJax 3.2.2 | 外链 `lib.baomitu.com` | 离线环境会退化（公式不渲染，文本仍在） |

---

## 2. 目录与职责

```
/home/gary/project/math_helper/
├── backend/                    13 个 py，2487 行
│   ├── main.py                 349  唯一入口：CORS、静态托管、13 个 import、25 个模块实例、31 条路由
│   ├── la_utils.py             104  唯一的公共层：矩阵/向量文本解析 + fmt() 分数格式化（仅 LA 用）
│   ├── quadratic.py            216  一元二次方程/二次函数
│   ├── circle.py               161  圆的方程与几何量
│   ├── inverse.py              102  反比例函数
│   ├── trigonometric.py        258  sin/cos/tan 图像
│   ├── exponential.py          170  y=b·a^x
│   ├── projection.py           444  五类立体图形三视图（纯手绘 matplotlib，无三维计算）
│   ├── la_basic.py             101  矩阵加/数乘/乘/逆
│   ├── la_echelon.py           113  初等变换/秩/线性方程组
│   ├── la_vectors.py           113  线性组合/相关性/秩/向量空间
│   ├── la_quadratic_form.py    238  内积/特征值/相似对角化/二次型/正定
│   └── la_space.py             118  基与坐标/基变换/线性变换
├── frontend/
│   ├── index.html               98  骨架 + 11 个 <script> 顺序加载（无打包器，顺序即依赖）
│   ├── css/main.css            1029  单文件全局样式，亮/暗两套 CSS 变量
│   └── js/
│       ├── app.js              942  MathModules 引擎（注册表/DOM 生成/校验/fetch/渲染/通知/暗色/缩放）
│       ├── categories.js        32  一级学科注册（3 个）
│       └── modules/*.js       1294  11 个文件，注册 25 个模块（一文件可注册多个）
├── docs/
│   ├── update_260818.md        243  平台化升级需求 v1.0（草案，2026-08-17）
│   └── （本文件 + STATUS.md + TASKS.md）
├── requirements.txt                 8 个依赖，全部无版本约束
└── .venv / .venv-py312.bak          3.10 可用 / 3.12 遗留（300MB）
```

**规模事实**：后端 2487 行 / 前端 3395 行（含 docs 243 行总计 6125）。单文件最大 `projection.py` 444 行（其中约 300 行是逐图形的硬编码绘制，几乎没有计算逻辑）。

---

## 3. 分层（实际存在的四层 + 缺失的三层）

| 层 | 位置 | 职责 | 状态 |
|---|---|---|---|
| L1 传输 | `backend/main.py` | 路由、pydantic 模型、`HTTPException`、静态托管 | 存在，但与 L2 耦合（错误码策略写在端点里） |
| L2 计算 | `backend/<module>.py` 的类方法 | 纯函数式：入参 → dict | 存在，无状态（仅 `QuadraticModule` 在 `__init__` 里存了个 `x` 符号） |
| L3 工具 | `backend/la_utils.py` | 文本解析、`fmt()` 分数显示 | **只服务 LA 的 5 个模块**；6 个几何模块各自复制了一套格式化与坐标轴装饰 |
| L4 表现 | `frontend/` | 注册、DOM、校验、请求、渲染 | 存在，`app.js` 同时承担框架 + 业务渲染工具 |
| — 领域层 | 无 | 无 `service`/`domain`，路由直接调类方法 | 缺失 |
| — 契约层 | 无 | pydantic 模型散落在 `main.py`，与前端字段靠人肉对齐 | 缺失（`STATUS.md` P0-2 的根因） |
| — 测试层 | 无 | 无 `tests/`、无 pytest 配置、无 CI | 缺失 |

结论：架构是"路由表 + 计算类"的两段式，没有中间抽象。2000 行规模够用，扩展到 50 个模块前必须补 L3 与测试。

---

## 4. 运行时与数据流

**启动方式（文件头注释给出，当前未部署）**

```bash
cd /home/gary/project/math_helper
.venv/bin/uvicorn backend.main:app --host 0.0.0.0 --port 8001 --reload
```

- `main.py:55-56` 用 `__file__` 反推 `BASE_DIR`，`FRONTEND_DIR = BASE_DIR/frontend`。
- `main.py:62` 把整个 `frontend/` 挂到 `/static`（所以 `/static/css/main.css`、`/static/js/app.js` 直接可访问）。
- `main.py:83-88` `GET /` 返回 `frontend/index.html`（`FileResponse`，非模板）。
- 单进程、单 worker、无持久化：**不落库、不写文件、无会话**，全部计算在内存完成。

**一次计算的时序**

```
浏览器                          FastAPI (main.py)               模块类                
  │ 点击"计算" / 切标签 / Enter      │                              │
  ├─ InputValidator.validateAll ────┤                              │
  ├─ buildRequestBody(inputs)       │                              │
  ├─ POST /api/... (JSON) ─────────►│ pydantic 解析成 *Request       │
  │                                 ├─ 参数语义校验（r>0、a≠0…）     │
  │                                 ├─ module.method(...) ─────────►│ sympy 精确计算
  │                                 │                              ├─ matplotlib 画 → BytesIO → SVG 字符串
  │                                 │◄──────── dict ───────────────┤
  │                                 ├─ "error" in result → HTTPException(4xx/5xx)
  │◄──── JSON ──────────────────────┤                              │
  ├─ render(data):                  │                              │
  │   plot_svg → #plot-container   │                              │
  │   matrix   → #plot-container（<table>）
  │   quickResultsFields → #quick-results
  │   steps[]  → #steps-res
  └─ MathJax.typesetPromise() 二次排版（含 $...$ 的学习区内容）
```

**关键事实**

1. **SVG 是字符串**，前端 `innerHTML` 直插（`app.js:868`），不走 `<img>`。所以缩放/拖拽是对内联 `<svg>` 加 CSS `transform`（`app.js:305-338`）。
2. **两次渲染**：业务字段一次（`render()`），公式一次（`triggerMathJax`，100ms 延迟）。矩阵结果是纯文本表格，不经 MathJax。
3. **无并发保护**：`isCalculating` 是全局布尔（`app.js:25, 788`），任一模块请求未完成时其它模块的计算会被静默丢弃。
4. **后端阻塞**：所有端点是 `async def` 但内部跑 sympy + matplotlib 同步计算，实际会阻塞事件循环；单 worker 下等于串行服务（`STATUS.md` P1-4）。

---

## 5. 后端路由（实测 31 条 `POST`）

| 组 | 路径 | 处理器 | 备注 |
|---|---|---|---|
| 几何 | `/api/geo/quadratic` **+** `/api/quadratic` | `process_quadratic` | 同一函数双装饰器 |
| 几何 | `/api/geo/circle` **+** `/api/circle` | `process_circle` | 同上 |
| 几何 | `/api/geo/inverse` **+** `/api/inverse` | `process_inverse` | 同上 |
| 几何 | `/api/geo/trigonometric` **+** `/api/trigonometric` | `process_trigonometric` | 同上 |
| 几何 | `/api/geo/exponential` **+** `/api/exponential` | `process_exponential` | 同上 |
| 几何 | `/api/geo/projection` **+** `/api/projection` | `process_projection` | 同上 |
| LA 4.1 | `/api/la/matrix_add` `matrix_scalar_mul` `matrix_mul` `matrix_inverse` | `la_basic_module.*` | 单路径 |
| LA 4.2 | `/api/la/elementary_transform` `matrix_rank` `linear_system` | `la_echelon_module.*` | 单路径 |
| LA 4.3 | `/api/la/linear_combination` `linear_dependence` `vector_rank` `vector_space` | `la_vectors_module.*` | 单路径 |
| LA 4.4 | `/api/la/inner_product` `eigen` `similarity` `quadratic_form_standardize` `positive_definite` | `la_quadratic_form_module.*` | 单路径 |
| LA 4.5 | `/api/la/basis_coordinates` `change_of_basis` `linear_transform` | `la_space_module.*` | 单路径 |
| 运维 | `GET /` `GET /health` | — | `/health` 的 `modules` 列表是**手写**的 25 个字符串（`main.py:98-103`） |

**别名不是重定向**：`@app.post("/api/geo/x")` 与 `@app.post("/api/x")` 叠在同一函数上，两条路由各自可用，没有 301。前端 11 个模块文件**全部使用不带前缀的旧路径**（`/api/quadratic` 等），`/api/geo/*` 实际无人调用——需求文档 §3.3 的"新前缀"只做了一半。

**错误语义不统一**：`quadratic / exponential / trigonometric` 把模块返回的 `error` 转成 `500`；`circle / projection` 转成 `400`；`inverse` 直接返回结果**不检查 error**（`main.py:188-192`）；LA 全体系用 `_la_result()` 统一转 `400`（`main.py:251-254`）。

---

## 6. 输入输出契约

### 6.1 通用响应形态

```jsonc
// 成功
{
  "operation": "…",        // 或 equation / shape 等业务字段
  "steps": ["1. …", "2. …"],   // 恒为字符串数组，可能含空串作分隔
  "matrix": [["1","2"],["3","4"]],  // LA 结果：字符串二维数组（fmt 已格式化）
  "plot_svg": "<svg …>…</svg>",     // 几何结果：完整 SVG 文档
  "…": "各模块自有字段，见下表"
}
// 失败（当前实现）
HTTP 400/500 + {"detail": "圆的半径 r 必须大于 0"}
```

> `steps` 里的编号、括号、空格全是后端拼好的文案，前端只做 `<p>` 包裹（`projection.js` / `trigonometric.js` 有少量 `startsWith('【')` 之类的样式判断）。

### 6.2 几何 6 模块

| 模块 | 请求体 | 成功返回字段 | 语义校验位置 |
|---|---|---|---|
| quadratic | `a,b,c: float` | `a,b,c,discriminant,roots[],has_real_roots,vertex{x_str,y_str},steps,plot_svg` | `main.py:119` a≠0；模块内再查一次 |
| circle | `x0,y0,r: float` | `equation,center,radius,steps,plot_svg` | `main.py:172` r>0 |
| inverse | `k: float` | `equation,quadrant,steps,plot_svg` | `main.py:190` k≠0 |
| trigonometric | `func:str, A,omega,phi: float` | `equation,period,amplitude,function_type,steps,plot_svg` | `main.py:207` A,ω>0；模块内再查 func 合法性 |
| exponential | `a,b: float` | `equation,base,coefficient,monotonicity,value_range,steps,plot_svg` | 仅模块内（`exponential.py:28-31`）|
| projection | `shape: str` | `shape,shape_key,description,projection_type,view_front/top/left,view_rule,view_summary,steps,plot_svg` | 模块内白名单（`projection.py:332`）|

### 6.3 矩阵与线性代数 19 模块

入参统一为**文本**（`A/B/matrix/vectors/basis1/basis2: str`，`k: str`），由 `la_utils.parse_*` 用 `sympify(rational=True)` 解析成 SymPy 对象。

| 端点 | 请求体 | 成功返回字段 |
|---|---|---|
| `matrix_add` | `A,B` | `operation,matrix,steps` |
| `matrix_scalar_mul` | `A,k` | `operation,matrix,steps` |
| `matrix_mul` | `A,B` | `operation,matrix,steps` |
| `matrix_inverse` | `matrix` | `operation（含 det）,matrix,steps` |
| `elementary_transform` | `matrix` | `operation,matrix(=rref),echelon_matrix,steps` |
| `matrix_rank` | `matrix` | `operation,matrix(=行阶梯形),rank,steps` |
| `linear_system` | `A,b` | `operation,matrix,solution_type,solution[]` 或 `solution_text`,steps |
| `linear_combination` | `vectors,target` | `operation,matrix,coeffs[]` 或 `result,steps` |
| `linear_dependence` | `vectors` | `operation,matrix,result,rank,steps` |
| `vector_rank` | `vectors` | `operation,matrix(=rref),rank,steps` |
| `vector_space` | `vectors` | `operation,matrix,dim,basis[],steps` |
| `inner_product` | `u,v` | `operation,inner_product,length_u,length_v,orthogonal("是"/"否"),cos,steps` |
| `eigen` | `matrix` | `operation,matrix,charpoly,eigenvalues,steps` |
| `similarity` | `matrix` | `operation,matrix(=Λ 或 A),diagonalizable,transform_matrix?,steps` |
| `quadratic_form_standardize` | `matrix` | `operation,matrix(=D),standard_form,positive_index,negative_index,transform_matrix,steps` |
| `positive_definite` | `matrix` | `operation,matrix(=对称化后),result,steps` |
| `basis_coordinates` | `vectors,target?` | `operation,matrix,dim,basis[],coords[]|null,steps` |
| `change_of_basis` | `basis1,basis2` | `operation,matrix,transform_matrix,steps` |
| `linear_transform` | `matrix` | `operation,matrix,dim_image,dim_kernel,steps` |

**文本格式约定（前端 textarea 直接透传给这些解析器）**

```
矩阵：行用 ; 或换行分隔，列用 , 或空白分隔      "1 2 3\n4 5 6"  ≡  "1 2 3; 4 5 6"
向量：整串用 , 空白 ; 任意分隔                   "1, 2, 3"
向量组：向量之间用 ; 或换行，向量内部同"向量"      "1 0\n0 1"  → 2 个二维向量
标量：sympify 可解析的任何写法                    "2/3"  "0.5"  "-1"
```

注意 `parse_vectors` 按 `;`/换行切分，因此**向量组的每一行是一个向量**（列向量），前端 placeholder 写的"每行一个向量"与此一致。

---

## 7. 前端模块注册机制

### 7.1 `MathModules.register(config)` 字段全集

| 字段 | 必需 | 默认 | 作用 |
|---|---|---|---|
| `name` | ✅ | — | 唯一标识；同时决定 DOM id：`panel-<name>` / `input-<name>-<id>` / `study-<name>` |
| `label` | ✅ | — | 二级标签文字 |
| `apiEndpoint` | ✅ | — | fetch 目标 |
| `inputs` | ✅ | — | `[{id,label,defaultValue,placeholder,type,hint,rows,options}]` |
| `category` | ❌ | `geometry` | 归属一级学科；未写则归"解析几何与函数" |
| `icon` / `color` | ❌ | `''` / `#3182ce` | 标签图标与按钮色 |
| `calcBtnText` / `calcBtnColor` | ❌ | `计算` / `null` | 按钮 |
| `inputsAsStrings` | ❌ | `false` | true → 请求体原样传字符串（LA 全用 true） |
| `buildRequestBody` | ❌ | 内置 | 自定义请求体；内置版对 `matrix`/`vector`/`inputsAsStrings` 传原文，其余 `parseFraction` |
| `validateInput` | ❌ | `null` | 返回 `true`=通过 / `string`=错误提示 / `undefined`=回落到默认校验 |
| `quickResultsFields` | ❌ | `[]` | `[{label, resolve(data), colorStyle?, html?}]`，`html:true` 时 `resolve` 直接给 HTML |
| `renderQuickResults` | ❌ | 默认渲染器 | 整体替换指标区 |
| `renderSteps` | ❌ | 默认渲染器 | 整体替换步骤区 |
| `studyContent` / `studyTitle` | ❌ | `''` / 自动生成 | 学习区（含 MathJax 公式）|

### 7.2 `inputs.type` 实际支持

| type | 生成控件 | 校验行为 |
|---|---|---|
| 缺省 | `<input type="text">` | 非空 + `parseFloat`/分数可解析 |
| `select` | `<select>` | 模块自定义 `validateInput` 直接返回 true |
| `matrix` | `<textarea rows=N>` | **仅非空**，格式合法性交给后端 |
| `vector` | `<input type="text">` | **仅非空**（注意：`basis_coordinates` 的可选 target 因此无法留空）|

### 7.3 `init()` 做了什么（`app.js:492-689`）

1. 补齐默认学科 `geometry`，给每个模块写入 `category`；未注册的 category 自动补一个壳。
2. 渲染一级标签：`<button class="category-btn" data-category><span class="category-icon">…</span><span class="category-label">…</span></button>`。
3. 遍历 `order`，为每个模块生成：二级标签 `.tab-btn[data-module][data-category]`、输入面板 `#panel-<name>.panel[data-category]`、学习区 `#study-<name>.study-section`。
4. 给 text/textarea 绑 `input`（清状态）、`blur`（校验）、`Enter`（计算）。
5. `DarkMode.init()`（localStorage `math_helper_dark_mode`）。
6. `switchCategory(localStorage['math_helper_active_category'] ?? categoryOrder[0])` → 内部再 `switchModule(该学科第一个模块)` → 自动 `calculate()`。

### 7.4 切换与计算

- `switchCategory(name)`：只切显隐 + `active` 类；空学科（`calculus`）走"🚧 建设中"分支，清空三个结果容器。
- `switchModule(name)`：同步一级标签高亮（`modules[name].category`）、显示该学科全部二级标签、激活当前面板与学习区、`calculate()`。
- `calculate(name)`：校验 → 置 `isCalculating` → 加载态 → `fetch` → `render` → 通知；`finally` 复位。
- `render(data, name)`：`plot_svg` > `matrix` > 占位，依次渲染图像区 / 指标区 / 步骤区，最后 `MathJax`。

---

## 8. 前后端映射（25 个模块）

| 前端文件 | 模块 name | 一级学科 | 后端端点 | 后端方法 |
|---|---|---|---|---|
| modules/quadratic.js | quadratic | geometry | `/api/quadratic` | `QuadraticModule.solve_and_plot` |
| modules/circle.js | circle | geometry | `/api/circle` | `CircleModule.calculate_and_plot` |
| modules/inverse.js | inverse | geometry | `/api/inverse` | `InverseModule.calculate_and_plot` |
| modules/trigonometric.js | trigonometric | geometry | `/api/trigonometric` | `TrigonometricModule.calculate_and_plot` |
| modules/exponential.js | exponential | geometry | `/api/exponential` | `ExponentialModule.calculate_and_plot` |
| modules/projection.js | projection | geometry | `/api/projection` | `ProjectionModule.calculate_and_plot` |
| modules/la_basic.js | matrix_add | linear_algebra | `/api/la/matrix_add` | `la_basic.matrix_add` |
| ″ | matrix_scalar_mul | linear_algebra | `/api/la/matrix_scalar_mul` | `la_basic.matrix_scalar_mul` |
| ″ | matrix_mul | linear_algebra | `/api/la/matrix_mul` | `la_basic.matrix_mul` |
| ″ | matrix_inverse | linear_algebra | `/api/la/matrix_inverse` | `la_basic.matrix_inverse` |
| modules/la_echelon.js | elementary_transform | linear_algebra | `/api/la/elementary_transform` | `la_echelon.elementary_transform` |
| ″ | matrix_rank | linear_algebra | `/api/la/matrix_rank` | `la_echelon.matrix_rank` |
| ″ | linear_system | linear_algebra | `/api/la/linear_system` | `la_echelon.linear_system` |
| modules/la_vectors.js | linear_combination | linear_algebra | `/api/la/linear_combination` | `la_vectors.linear_combination` |
| ″ | linear_dependence | linear_algebra | `/api/la/linear_dependence` | `la_vectors.linear_dependence` |
| ″ | vector_rank | linear_algebra | `/api/la/vector_rank` | `la_vectors.vector_rank` |
| ″ | vector_space | linear_algebra | `/api/la/vector_space` | `la_vectors.vector_space` |
| modules/la_quadratic_form.js | inner_product | linear_algebra | `/api/la/inner_product` | `la_quadratic_form.inner_product` |
| ″ | eigen | linear_algebra | `/api/la/eigen` | `la_quadratic_form.eigen` |
| ″ | similarity | linear_algebra | `/api/la/similarity` | `la_quadratic_form.similarity` |
| ″ | quadratic_form_standardize | linear_algebra | `/api/la/quadratic_form_standardize` | `la_quadratic_form.quadratic_form_standardize` |
| ″ | positive_definite | linear_algebra | `/api/la/positive_definite` | `la_quadratic_form.positive_definite` |
| modules/la_space.js | basis_coordinates | linear_algebra | `/api/la/basis_coordinates` | `la_space.basis_coordinates` |
| ″ | change_of_basis | linear_algebra | `/api/la/change_of_basis` | `la_space.change_of_basis` |
| ″ | linear_transform | linear_algebra | `/api/la/linear_transform` | `la_space.linear_transform` |

**命名不一一对应的地方**（改代码时容易踩）：文件名 ≠ 模块名（`la_basic.js` 里 4 个模块）；一级学科的文件名是 `categories.js` 而非 `category.js`；后端类名带 `Module` 后缀但方法名不带 `calculate_and_plot` 前缀（除几何 6 个）。

---

## 9. 新增一个数学模块：要改哪几处

**必需 4 处**，可选 2 处。

### ① `backend/<name>.py` — 计算类

```python
"""一句话说明。"""
from typing import Dict
from backend.la_utils import parse_matrix, fmt, matrix_to_list   # 仅矩阵类需要


class FooModule:
    def calculate_and_plot(self, x: float) -> Dict:      # 命名与 6 个几何模块对齐
        try:
            # …计算…
            return {"equation": "y = x", "steps": ["1. …"], "plot_svg": svg_string}
        except Exception as e:
            return {"error": f"Foo 模块内部错误: {e}"}
```

约定：**失败绝不抛异常，一律 `return {"error": "..."}`**（路由层再转 HTTP 状态码）。

### ② `backend/main.py` — 三小段

```python
from backend.foo import FooModule          # 1) 文件顶部 import 区（26-36 行）
foo_module = FooModule()                   # 2) 实例化区（67-77 行）

class FooRequest(BaseModel):               # 3) 请求模型 + 路由
    x: float = Field(..., description="…")

@app.post("/api/geo/foo")                  # 新模块用带前缀路径；只保留一条，不要双装饰器
async def process_foo(req: FooRequest):
    result = foo_module.calculate_and_plot(req.x)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result
```

同时手改 `health_check()` 的 `modules` 列表（`main.py:98-103`）——这是重复维护点，见 `TASKS.md` P2-4。

### ③ `frontend/js/modules/<name>.js` — 注册

```js
MathModules.register({
  name: 'foo',
  label: '示例模块',
  icon: '📈',
  color: '#3182ce',
  apiEndpoint: '/api/geo/foo',
  calcBtnText: '计算',
  inputs: [
    { id: 'x', label: 'x =', defaultValue: '1', placeholder: '支持 3/4、0.5' }
  ],
  quickResultsFields: [
    { label: '解析式：', resolve: (d) => d.equation || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 示例模块</div>
    <div class="study-grid"><div class="study-card"><h4>要点</h4><p>$y=x$</p></div></div>
  `
});
```

矩阵类模块额外写 `category: 'linear_algebra'`、`inputsAsStrings: true`、`type: 'matrix'`/`'vector'`。

### ④ `frontend/index.html` — 加一行 `<script>`

```html
<script src="/static/js/modules/foo.js"></script>
```

放在对应分组注释下（84-96 行）。**顺序有依赖**：`app.js` → `categories.js` → `modules/*.js`；漏加这行模块永远不会出现。

### 可选 ⑤ `frontend/js/categories.js` — 只在需要新一级学科时

### 可选 ⑥ `backend/main.py` 的 `/health` 清单 + `requirements.txt` — 若引入新依赖

**验收清单（人工，3 分钟）**：`/health` 能看到新 name → 前端一级/二级标签出现 → 默认值可直接算 → 错误输入返回 400 且提示可读 → 切到别的学科再切回来仍正常 → 暗色模式样式没崩。

---

## 10. 新增一级学科：改 2 处

1. `frontend/js/categories.js` 追加 `MathModules.registerCategory({name,label,icon,color})`；
2. 新模块 JS 里写 `category: '<name>'`。

`app.js` 无需改动（占位学科只要不挂模块就自动显示"建设中"）。后端如需前缀隔离，按 `/api/<subject>/...` 取名即可，框架不校验。

---

## 11. 隐含约定（新人必读，都是当前代码真实依赖的）

1. **`steps` 必须是字符串数组**，前端逐条 `<p class="step-line">`；元素里带 HTML 会被当文本转义（除 `projection`/`trigonometric` 自定义渲染器，它们只判断前缀）。
2. **错误有两条互不兼容的通道**：模块 `return {"error":...}` → 路由抛 `HTTPException` → 响应体是 `{"detail": ...}`；而前端 `render()` 只认 `data.error`。当前 400/500 会被显示成"计算完成 ✓ + 空结果"。（`STATUS.md` P0-2）
3. **数字格式化在后端**（`la_utils.fmt` / 各模块 `_format_value_smart`），前端不做任何数学处理，只拼字符串。矩阵单元格是**字符串**，不是 number。
4. **`plot_svg` 是完整 `<svg>` 文档字符串**，前端直接 `innerHTML`；不经过 `<img>`，所以 `matplotlib` 的 `width/height`（pt）会原样生效。
5. **一个 JS 文件可注册多个模块**，`name` 才是主键；`panel-<name>`、`input-<name>-<id>`、`study-<name>` 三个 id 必须由框架生成，不要在模块里手写。
6. **不写 `category` 就归"解析几何与函数"**，所以几何 6 个模块的注册文件里没有 `category` 字段——这不是遗漏。
7. **无打包器**，所有脚本靠 `index.html` 的顺序；没有模块化 `import/export`，全局只有一个 `MathModules`。
8. **后端是唯一可信计算方**，前端校验只做"非空 + 可解析成数字"，矩阵/向量格式合法性完全依赖后端。

---

## 12. 与 `docs/update_260818.md` v1.0 的关系

该文档是 2026-08-17 的**需求草案**，commit `8cf2996`（"平台化架构升级：两级标签 + 矩阵与线性代数 19 个模块"）已把其中大部分落地：两级标签、`/api/la/*` 19 个端点、SymPy 精确分数、矩阵表格渲染、`calculus` 占位学科、`localStorage` 记忆学科。

未落地/半落地的条目（初等变换逐步过程、求逆分步、Gram–Schmidt、矩阵行列数选择器、线性变换规则输入、路由前缀收口）在 `STATUS.md` §7 逐条列出，对应任务在 `TASKS.md` 的 `F*` 编号。
