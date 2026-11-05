# STATUS — 代码现状与技术债

> 基线：`master` @ `bb60804`（工作树干净）· 更新 2026-11-05
> 方法：全量通读 backend 13 个 py / frontend 11 个模块文件 + `app.js` / `main.css`；在 `./.venv` 内做过一次**只读导入**（`import backend.main`，枚举 `app.routes`，得到 31 条 API 路由与 25 个模块名）。
> **未做**：未启动 uvicorn、未发 HTTP 请求、未跑任何测试（按交接约束，需要跑先确认）。

---

## 1. 结论（先看这段）

**能跑，但没在跑。** `./.venv` 已经是 **Python 3.10.12** 且依赖齐全（fastapi 0.162.0 / sympy 1.14.0 / matplotlib 3.10.9 / pydantic 2.14.2 实测可 import），**与交接说明"`.venv` 是 3.12 建的、跑不起来"不符**——旧环境已改名为 `.venv-py312.bak`（300MB），新的 3.10 环境是今天 15:49 建好的。但机器上**没有 systemd 单元、没有 uvicorn 进程、8000/8001 无监听**，即当前处于"代码可运行、服务未部署"状态。

**功能面**：需求文档 v1.0 的架构目标基本达成——两级学科标签、19 个线性代数模块、SymPy 精确分数、矩阵表格、`calculus` 占位学科、学科记忆都实现了，共 **25 个模块 / 31 条路由 / 2487 行后端**。

**三个必须优先修的**（都不是"风格问题"，是会直接毁掉体验的）：

1. **`main.css` 少了一个 `}`**（`main.css:808-861`）——整个"一级学科卡片"样式被关进 `@media (max-width:600px)` 里，**桌面端一级标签退化成浏览器默认按钮**。这是接手前那次未提交改动带进来的。
2. **错误契约断裂**：后端 400/500 返回 `{"detail": ...}`，前端只认 `data.error`（`app.js:823-831, 852`）——任何参数错误都会显示 **"计算完成 ✓" + 空结果**。
3. **matplotlib 图对象在异常路径不关闭**（`projection.py:380-445`、`quadratic.py:157-216`）——一次绘制异常就泄漏一个 Figure，长期运行会累积。

---

## 2. 仓库现状

| 项 | 现状 | 风险 |
|---|---|---|
| 分支 | `master`，无远端（`git branch -vv` 无 upstream） | **单点**：硬盘坏了代码就没了 |
| 提交 | `bb60804` snapshot（含接手前 index.html/app.js/main.css 改动）← `8cf2996` 平台化升级 | 历史只有 2 个提交，无粒度 |
| 工作树 | clean | 接手前的未提交改动已被 `bb60804` 固化，**不是本次改动** |
| 遗留文件 | `backend/quadratic.py.bak`、`frontend/index.html.bak`、`backend/__pycache__/`（3.10 与 3.12 两套 pyc）、`.venv-py312.bak/`(300MB) | 均被 `.gitignore` 覆盖（`*.bak`/`__pycache__`/`.venv`），不影响 git，但占空间、易误读 |
| 文档 | `docs/update_260818.md`（需求草案）+ 本次三份 | 无 README、无部署说明、无 API 契约文档 |
| 测试 | **0 个**，无 pytest/CI 配置 | 任何改动都没有回归网 |

---

## 3. 运行环境

| 项 | 值 | 来源 |
|---|---|---|
| OS / Python | Ubuntu 22.04 / 3.10.12 | `python3 --version` |
| 项目 venv | `./.venv`，3.10.12，273MB，依赖齐全 | 实测 `import` 通过 |
| 旧 venv | `./.venv-py312.bak`，`pyvenv.cfg` 写着 `version=3.12.3` | 可直接删除（需确认） |
| 系统 python | 无 fastapi/sympy/matplotlib/pydantic（只有 numpy 2.2.6） | 所以**必须**用 `.venv/bin/python` |
| 服务 | 无 systemd unit；无 uvicorn 进程；8000/8001 无监听 | `systemctl list-units` / `ps` / `ss` |
| 端口约定 | 文件头注释写 `--port 8001` | `main.py:13` |
| 依赖声明 | `requirements.txt` 8 项**全部无版本锁** | 复现性为零 |

---

## 4. 功能完成度（25 模块）

图例：✅ 可用 ｜ ⚠️ 可用但有已知缺陷 ｜ ❌ 未实现

### 4.1 解析几何与函数（6，一级学科 `geometry`）

| 模块 | 后端 | 前端 | 状态 | 备注 |
|---|---|---|---|---|
| 二次函数 | `quadratic.py` | `quadratic.js` | ✅ | 判别式/根/顶点/对称轴，SVG 自适应视窗，质量最高的一个 |
| 圆 | `circle.py` | `circle.js` | ✅ | 同样板；含坐标轴交点 |
| 反比例函数 | `inverse.py` | `inverse.js` | ⚠️ | 端点不检查 `error`（`main.py:192`），异常会以 200 返回 |
| 三角函数 | `trigonometric.py` | `trigonometric.js` | ⚠️ | 分数输入被 `parseFloat` 截断（见 5.4） |
| 指数函数 | `exponential.py` | `exponential.js` | ⚠️ | 固定视窗 [-6,6]×[-1,10]，b 稍大曲线就出框；无 inf/nan 防护 |
| 投影与视图 | `projection.py` | `projection.js` | ✅ | 5 种立体的三视图 + 立体示意，全硬编码绘图 |

### 4.2 矩阵与线性代数（19，一级学科 `linear_algebra`）

| 子模块 | 端点 | 状态 | 备注 |
|---|---|---|---|
| 矩阵加/数乘/乘/逆 | 4 | ✅ | 分步文案逐元素展开（乘法 >12 元素时省略展开） |
| 初等变换 | 1 | ⚠️ | 只给"行阶梯形 + 最简形"两个矩阵，**没有逐步变换过程**（需求 §4.2 要求"逐步演示"） |
| 矩阵的秩 | 1 | ✅ | 给行阶梯形 + 秩 |
| 线性方程组 | 1 | ✅ | 三分类（唯一/无穷多/无解）+ 秩判定，`linsolve` 通解带自由变量 |
| 线性组合/相关性/向量组秩/向量空间 | 4 | ✅ | 相关性里步骤编号重复（见 5.8） |
| 内积/长度/正交 | 1 | ⚠️ | **无 Gram–Schmidt 正交化**（需求 §4.4 明确要求"可含"） |
| 特征值/特征向量 | 1 | ✅ | 特征多项式 + 重数 + 各特征向量 |
| 相似对角化 | 1 | ✅ | 可/不可对角化两分支，可逆时给 Λ 与 P |
| 配方法化标准形 | 1 | ⚠️ | 零主元边界会抛 `ZeroDivisionError`（见 5.5） |
| 正定判定 | 1 | ✅ | 顺序主子式逐步列出 |
| 基与坐标 | 1 | ⚠️ | 后端支持 target 留空只求基，**前端校验不让留空**（见 5.4） |
| 基变换 | 1 | ⚠️ | 非方阵基会抛异常而非返回友好错误（见 5.5） |
| 线性变换 | 1 | ✅ | 列空间/零空间/维数定理 |

---

## 5. 明显问题清单（按严重度）

### P0-1 桌面端一级学科标签样式完全失效 — `frontend/css/main.css:808-861`

`@media (max-width: 600px) {` 在 808 行打开，`.study-grid` 之后**没有闭合**，直接接了 `/* 一级学科标签栏 */` 段（865 行起）。实测嵌套栈：865 行的 `.category-tabs` 正处于 `@media (max-width: 600px)`（808 行）**内部**——它本该是顶层规则；917 行的第二个 `@media (max-width:600px)` 甚至嵌套在这个媒体查询里面（合法但毫无意义）。

后果：**宽度 >600px 时（即所有桌面浏览器）这 7 条规则一条都不生效**，一级标签是无卡片、无间距、无高亮的默认 `<button>`；同时 808-861 之间的移动端规则照常生效。这解释了为什么"接手前的改动看起来做了卡片式设计、实际打开却是丑的"。

判定依据：纯静态括号配平（已用脚本统计每个选择器的嵌套深度），不需要跑浏览器。修复只需在 861 行补一个 `}`。

### P0-2 错误响应契约不一致 → 参数错误显示成"计算完成 ✓" — `frontend/js/app.js:823-831, 852` × `backend/main.py` 全部端点

- 后端：`raise HTTPException(status_code=400/500, detail=...)` → FastAPI 返回 `{"detail": "..."}`。
- 前端：`fetch(...).then(res => res.json()).then(data => { this.render(data); if (data.error) ... else Notifications.success('计算完成 ✓') })`。

`data.error` 永远是 `undefined`（字段叫 `detail`），于是：指标区回落成 `-`、图像区显示"暂无图像数据"、步骤区空、**右上角绿字"计算完成 ✓"**。用户完全无法区分"算完没结果"和"算错了"。

影响面：所有 25 个模块的**所有校验失败路径**（a=0、r≤0、矩阵不同型、A 列数≠B 行数、非方阵求逆……）。修法是单点：`render()` 前置 `if (!res.ok) { data = { error: (await res.json()).detail } }`，或后端统一改成 200 + `{"error": ...}`（不推荐，破坏 REST 语义）。

### P0-3 matplotlib Figure 异常路径泄漏 — `backend/projection.py:380-445`、`backend/quadratic.py:157-216`、几何 6 模块同构

模式统一是：

```python
plt.clf()
fig, ax = plt.subplots(...)   # 或 fig = plt.figure(...)
... 可能抛异常的绘制代码（字体、坐标、ax.text、patch）...
buf = BytesIO(); plt.savefig(buf, ...); plt.close(fig)
return {...}
except Exception as e:
    return {"error": ...}     # ← 没有 plt.close(fig)
```

任何绘制异常都会留下一个未关闭的 Figure。matplotlib 只在 `plt.close` 或进程退出时释放；**pyplot 全局 figure manager 会一直持有它**，长期运行（每次请求一个图）内存单调增长直到 OOM。`projection.py` 每次还建 14×7 英寸、7 个子图，最重。

修法：`fig = None` → `finally: plt.close(fig) if fig else None`（不要只改 projection，6 个几何模块一起改）。

### P1-4 三角函数模块分数输入被静默截断 — `frontend/js/modules/trigonometric.js:45-47`

```js
A: parseFloat(document.getElementById('input-trigonometric-A').value),
```

输入 `1/2` 时：`InputValidator._tryParse` 认它是 0.5（`app.js:194-202`，通过校验），但 `buildRequestBody` 用 `parseFloat("1/2")` = **1**。请求体变成 A=1，用户看到的图是错的，且没有任何提示。同文件 `omega`、`phi` 同病。`projection.js:41-45` 没有数值输入，不受影响；其余模块走默认 `buildRequestBody` → `parseFraction`，正确。

修法：改用 `app.js` 里的 `parseFraction`（目前是闭包内私有函数，需要导出到 `MathModules` 或抽成全局工具）。

### P1-5 `basis_coordinates` 的可选 target 无法留空 — `frontend/js/modules/la_space.js:18` × `app.js:147-153`

placeholder 写"逗号或空格分隔，**留空则只求基**"，后端 `la_space.py:29` 也判断了 `if target_text and target_text.strip()`。但前端 `InputValidator` 对 `type: 'vector'` 一律"非空才通过"，留空直接 `Notifications.warning('请输入有效的数值后再计算')`，函数根本发不出去。功能被前端废掉一半。

修法：给 input 增加 `optional: true`，校验器跳过空的 optional 字段，请求体传 `""`。

### P1-6 同步重计算跑在 `async def` 里，阻塞事件循环 — `backend/main.py` 全部 25 个端点

所有端点是 `async def`，内部直接调 sympy + matplotlib（`savefig` 是 CPU 密集，单个 SVG 几十到几百毫秒；`eigen`/`rref` 矩阵大一点更久）。`async def` 不会自动切线程，**整个事件循环被独占**：一个用户的图没画完，其他所有请求（包括 `GET /` 和 `/health`）都在排队。当前单 worker 单进程，等于串行服务。

修法二选一：把端点改成普通 `def`（FastAPI 自动丢线程池），或 `await run_in_threadpool(...)`。配合 P1-7 的输入上限一起做。

### P1-7 输入无尺寸/数值上限，`sympify` 解析不可信文本 — `backend/la_utils.py:19-73`、`exponential.py:20-24`

- `parse_matrix` / `parse_vector` 对每个单元格 `sympify(c, rational=True)`，**没有任何长度、行列数、元素量级限制**。粘贴一个 500×500 的矩阵足以让 `rref`/`det`/`eigen` 卡死进程（无超时、无 worker 隔离）。
- pydantic 的 `float` 接受 `Infinity` / `NaN`（Python `json` 允许这两个字面量）。`exponential.py:22` 的 `int(val)` 遇到 `inf` 抛 `OverflowError`；`quadratic.py:48` 的 `np.linspace` 遇到 `nan` 会产出空图。表现为 500 + 前端"计算完成 ✓"。
- `sympify` 内部走 Python AST + `eval`，SymPy 官方文档明确警告不要用于未净化输入。**是否可被利用我没有实测**，所以只作为"需评估"项，不作为已确认漏洞。

修法：`Field(..., ge=..., le=...)` + `math.isfinite` 守卫；矩阵 `rows*cols <= 100`、向量组 `<= 10` 个；超限返回 400。

### P2-8 `_lagrange_reduce` 零主元分支会除零 — `backend/la_quadratic_form.py:23-45`

`A[k,k] == 0` 时用 2×2 变换 `T=[[1,1],[1,-1]]` 造平方项，但没检查造完是否仍为 0。静态推导：`A = [[0,1],[1,-2]]` → 变换后 `B[k,k] = 0 + 2·1 + (-2) = 0`，紧接着 `c = B[k,j] / B[k,k]` 除零 → 被 `except` 吞掉 → 用户看到"配方法失败: division by zero"。数学上这是"该二次型需要换用另一个变量对"，属于实现缺口而非用户输入错误。

### P2-9 `change_of_basis` 对非方阵调用 `det()` — `backend/la_space.py:60-65`

只校验了 `A.shape == B.shape`，没校验方阵。传入 2 个三维向量（3×2）时 `A.det()` 抛 `NonSquareMatrixError`，用户看到"基变换失败: …"，而正确提示应是"需要 n 个 n 维向量才能构成基"。

### P2-10 路由双份 + `/health` 手写清单 — `backend/main.py:98-103, 115-214`

6 个几何模块各有两条路径指向同一函数；`/health` 的 `modules` 数组是手工维护的 25 个字符串，与真实注册表无关联。新增模块时漏改 `/health` 不会有任何报错，只是清单慢慢失真。同时前端 11 个模块文件全部在用**不带前缀**的旧路径，`/api/geo/*` 无人调用——需求文档 §3.3 的"新前缀"实际只完成了一半。

### P2-11 CORS 配置不合法组合 — `backend/main.py:44-50`

`allow_origins=["*"]` + `allow_credentials=True`。按 CORS 规范，带凭据时不允许通配符，Starlette 会回显具体 Origin 或直接不匹配。本项目不用 Cookie，所以现在没炸；但这是"抄来的模板配置"，改成 `allow_credentials=False` 或显式白名单即可。

### P2-12 错误状态码三套并存

| 模块组 | 失败时 |
|---|---|
| quadratic / exponential / trigonometric | `500` |
| circle / projection | `400` |
| inverse | **完全不检查，200 + `{"error":...}`** |
| LA 全部 | `400`（经 `_la_result`） |

参数错误用 500 会污染监控、掩盖真 bug。应统一：用户输入问题 `400`，服务端异常 `500`。

### P3-13 重复代码：6 个几何模块各抄一份格式化 + 坐标轴装饰

`_format_value_smart` 在 `quadratic.py:45`、`circle.py:17`、`inverse.py:16`、`trigonometric.py:20`、`exponential.py:20`、`projection.py:20` 出现 6 次，实现互不相同（有的用 `Rational(str(round(x,6)))`，有的 `nsimplify`，有的只 `round(4)`），导致**同一个数在不同模块显示不一致**。坐标轴美化（隐藏 spine、画箭头、标 x/y/O、`set_aspect('equal')`）也复制了 6 份，约 25 行 × 6。`la_utils.py` 的 `fmt()` 是唯一正确的方向，但没有被几何模块使用。

### P3-14 步骤文案小错 — `backend/la_vectors.py:63,69`

线性相关分支先 append `"4. 存在非平凡线性关系"`，随后又 append `"4. 极大无关组为…"`，出现两个 4。同类问题：`la_echelon.linear_system` 无解分支只有 3 步但前面写了"3."，属文案不严谨。

### P3-15 工程基建缺失

无 README、无 `requirements` 版本锁、无 lint/format 配置、无 `tests/`、无 CI、无部署单元。`requirements.txt` 里 `python-multipart`/`jinja2` 当前代码根本没用（无表单、无模板）。

---

## 6. 技术债清单

| ID | 债务 | 影响 | 修复成本 | 建议批次 |
|---|---|---|---|---|
| D1 | 无测试（0 覆盖） | 任何重构都是盲改；25 个模块的数学正确性无回归保护 | 中（先做 25×2 = 50 个 smoke 用例） | B |
| D2 | 前后端契约靠人肉对齐（无 OpenAPI 生成、无 TS/无 schema 共享） | P0-2 这类断裂必然复发 | 小（先统一错误形态）+ 中（后加 response_model） | A |
| D3 | 几何模块无公共绘图层 | 6 份格式化逻辑，显示不一致，改一处要改六处 | 中（抽 `backend/plot_utils.py`） | C |
| D4 | 计算与 HTTP 同文件、同进程、同步阻塞 | 无法水平扩展；一个慢请求拖垮全站 | 中（端点改 def + 输入上限） | B |
| D5 | 无版本锁 | 换机重建依赖可能拿到不兼容的 fastapi/pydantic 2.x | 小（`pip freeze > requirements.lock`） | A |
| D6 | 无远端仓库 | 代码单点 | 小（他决定托管位置） | A |
| D7 | `/health` 与实际注册表脱钩 | 运维误判 | 小（由模块列表生成） | C |
| D8 | 需求文档与实现脱节（文档仍写"6 个模块""待评审"） | 新人/后续 agent 按错前提工作 | 小（改文档状态 + 补 §7 差距表） | A |

---

## 7. 与 `docs/update_260818.md` v1.0 的差距

需求文档写于 2026-08-17，状态"待评审"；commit `8cf2996` 已经把主体实现了。逐条对照：

| 需求条款 | 要求 | 现状 | 差距 |
|---|---|---|---|
| §3.1 两级标签 | 一级学科 + 二级模块 | 已实现（`categories.js` + `app.js:529-554`） | 无（但被 P0-1 CSS 缺陷遮蔽） |
| §3.2 `registerCategory` + `category` 字段 | 保持旧注册兼容 | 已实现，缺省归 `geometry` | 无 |
| §3.3 `/api/geo/*` 新前缀 + 旧路由兼容 | 新前缀为主，旧路由保留或 301 | 双装饰器别名，**无 301**；前端全用旧路径 | 半落地：新前缀实际无人用，未收口 |
| §3.3 `calculate_and_plot()` 约定不变 | 几何模块保持 | 已保持 | 无 |
| §4.1 矩阵基本运算 4 项 | 含"分步消元过程"（求逆） | 4 项都有；求逆只给 `det` 与公式，**无消元过程** | 未实现"分步消元" |
| §4.2 初等变换"逐步演示" | 行/列变换逐步 | 只输出行阶梯形 + 最简形两个快照 | **未实现逐步过程** |
| §4.2 秩 / 线性方程组 | 三分类 + 步骤 | 已实现 | 无 |
| §4.3 向量组 4 项 | 组合/相关性/秩/空间 | 已实现 | 无 |
| §4.4 内积"可含 Gram–Schmidt" | 正交化 | 未实现 | **未实现**（无 `gram_schmidt`） |
| §4.4 特征值/相似/二次型/正定 | 5 项 | 已实现 | 二次型零主元边界有 bug（P2-8） |
| §4.5 维数基坐标/基变换/线性变换 | 3 项 | 已实现 | 基变换非方阵校验缺失（P2-9） |
| §5.1 一级标签样式（换行、高亮、过渡、暗色） | 卡片式可配置色 | CSS 已写但被 P0-1 关进移动端；`--cat-color` 变量在接管前改动中被删，学科色不再生效 | 未达成 |
| §5.3 矩阵输入"行列数选择器 / 可视化编辑器" | 结构化输入组件 | 只有 `<textarea>`，行列靠文本换行 | **未实现**，文档自己也写了"后续单独出设计文档" |
| §5.4 矩阵结果表格 + 分数 | 表格、精确分数 | 已实现（`.matrix-table` + `fmt()`） | 无 |
| §6 新增学科免改框架 | 只注册即可 | 已实现（`calculus` 占位可验证） | 无 |
| §6 后端按学科分目录 `backend/calculus/` | 目录隔离 | 仍是平铺 `backend/*.py` | 未做（当前规模可接受） |
| §8.2 ≥15 功能点 | 19 | 19 | 无 |
| §8.5 空壳学科 | 显示"建设中" | 已实现（`app.js:761-776`） | 无 |

**一句话总结**：文档描述的是"从 6 模块扩到 25 模块 + 两级导航"，这件事已经做完；**真正欠的是文档里那些"过程性"要求**（初等变换逐步、求逆消元逐步、Gram–Schmidt、矩阵维度选择器）和**工程质量**（P0 三项、测试、版本锁）。

---

## 8. 我不能确认的部分（诚实边界）

1. **没跑过接口**：所有"返回值长这样"的判断来自读码 + 只读导入，不是 HTTP 实测。要确认错误契约（P0-2），一条命令即可：`curl -s -o /dev/null -w '%{http_code}' -X POST localhost:8001/api/circle -H 'Content-Type: application/json' -d '{"x0":0,"y0":0,"r":-1}'`，再 `curl` 看 body。
2. **没在浏览器里打开过**：P0-1 是括号配平的静态结论（确定性很高），但"桌面端到底多丑"我没看到截图。
3. **`sympify` 的可利用性未验证**：只确认代码路径无净化与无尺寸上限，未构造 payload。
4. **`eigen`/`rref` 的实际耗时未测**：P1-6 的影响程度（几十 ms 还是几秒）需要压测才能定量。
5. **`.venv-py312.bak` 能否直接删**：不确定是否有脚本引用它，需他确认后再删。
