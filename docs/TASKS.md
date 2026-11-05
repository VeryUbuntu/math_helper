# TASKS — 下一步开发清单

> 配套：`ARCHITECTURE.md`（怎么连的）、`STATUS.md`（哪里坏了，P0/P1/P2 编号即本文引用）
> 生成于 2026-11-05，基线 `bb60804`。**本文件只是清单，源码一行未改。**
> 每条都写了：改哪个文件、怎么验收、风险与回滚。他点头后我直接改本机项目（他的授权），或者转成 node-fleet 工单执行。

---

## 0. 先约定执行方式

| 类型 | 谁来动 | 说明 |
|---|---|---|
| `backend/*.py`、`frontend/**`、`requirements.txt` | 他确认后，**我直接改**（他已授权 ubuntu-dev 项目读写） | 改前 `git stash`/分支，改后跑验收 |
| 装包、重建 venv、起 uvicorn / systemd | **node-fleet 工单** | 系统层，我不动 |
| 删 `.venv-py312.bak`（300MB） | **node-fleet 工单** | 破坏性，需 `--triage` 等他 promote |

**验证基座**：`./.venv` 已可用（3.10.12 + fastapi 0.162 + sympy 1.14 + matplotlib 3.10.9）。所有验收命令都以 `./.venv/bin/python` 为准，不要用系统 python（系统 python 没有 fastapi/sympy）。

---

## 1. 优先级总表

| ID | 优先级 | 标题 | 改动量 | 涉及文件 |
|---|---|---|---|---|
| A1 | **P0** | 补 CSS 缺失的 `}`，恢复桌面端学科卡片 | 1 行 | `frontend/css/main.css` |
| A2 | **P0** | 统一前后端错误契约（`detail` → `error`） | ~15 行 | `frontend/js/app.js` |
| A3 | **P0** | 修复 matplotlib Figure 泄漏（`finally: close`） | ~30 行 | 6 个几何 py |
| A4 | P1 | 三角函数分数输入被截断 | ~6 行 | `frontend/js/app.js` + `trigonometric.js` |
| A5 | P1 | `basis_coordinates` 允许 target 留空 | ~12 行 | `app.js` + `la_space.js` |
| A6 | P1 | 输入体积/数值上限 + `isfinite` 守卫 | ~40 行 | `main.py` + `la_utils.py` |
| A7 | P1 | 计算移出事件循环（`async def` → `def`） | 25 处 `def` | `backend/main.py` |
| A8 | P1 | 统一错误状态码（400 = 用户输入，500 = 内部） | ~10 行 | `backend/main.py` |
| B1 | P1 | 建立最小测试集（25 模块 × 正/负例） | 新文件 ~200 行 | `tests/`（新建） |
| B2 | P2 | `_lagrange_reduce` 零主元兜底 | ~15 行 | `la_quadratic_form.py` |
| B3 | P2 | `change_of_basis` 方阵校验 | ~5 行 | `la_space.py` |
| B4 | P2 | 路由收口 `/api/geo/*` + `/health` 由注册表生成 | ~50 行 | `main.py` + 6 个 js |
| B5 | P2 | 锁依赖版本 + 补 README | 新文件 | `requirements.txt` / `README.md` |
| C1 | P3 | 抽 `backend/plot_utils.py` 去重（6 份格式化/坐标轴） | ~250 行移动 | 6 个几何 py + 新文件 |
| C2 | P3 | 步骤文案编号修正 | ~5 行 | `la_vectors.py`、`la_echelon.py` |
| C3 | P3 | 清理 `.bak` / `__pycache__` / 无用依赖 | — | 仓库 + venv |
| F1 | P2 | 初等变换"逐步过程"（需求 §4.2 未实现） | ~80 行 | `la_echelon.py` + `la_echelon.js` |
| F2 | P2 | 求逆"分步消元"（需求 §4.1 未实现） | ~60 行 | `la_basic.py` |
| F3 | P2 | Gram–Schmidt 正交化（需求 §4.4 未实现） | ~60 行 | `la_quadratic_form.py` + js |
| F4 | P3 | 矩阵维度选择器（需求 §5.3 未实现） | ~120 行 | `app.js` + `main.css` |
| F5 | P3 | 线性变换支持"规则文本"输入（需求 §4.5） | ~80 行 | `la_space.py` + js |
| G1 | P3 | 提交历史整理 + 建远端 | — | git / 托管 |

---

## 2. 批次 A：今天就该做的（P0/P1，纯改错，不改设计）

### A1 — 补 CSS 缺失的 `}`（STATUS P0-1）

- **文件**：`frontend/css/main.css`
- **改动**：在 **861 行**（`.study-grid { … }` 之后、`/* 一级学科标签栏 */` 注释之前）插入一个 `}`，闭合 808 行打开的 `@media (max-width: 600px)`。
- **验收**：
  ```bash
  cd /home/gary/project/math_helper && ./.venv/bin/python - <<'PY'
  import re
  src=open('frontend/css/main.css',encoding='utf-8').read().split('\n')
  d=0; bad=[]
  for i,l in enumerate(src,1):
      if re.match(r'\s*\.category-(tabs|btn|icon|label)',l): bad.append((i,d))
      d+=l.count('{')-l.count('}')
  print("深度为0才正确:", all(x[1]==0 for x in bad), bad[:3], "最终深度", d)
  PY
  ```
  期望：`深度为0才正确: True … 最终深度 0`；
  再开浏览器（或 curl `GET /`）确认桌面宽度下三个学科是**并列卡片**、当前学科蓝色渐变高亮。若能看到截图，我再验一次。
- **风险/回滚**：一行，`git checkout -- frontend/css/main.css`。

### A2 — 统一错误契约（STATUS P0-2）

- **文件**：`frontend/js/app.js`（`calculate()`，818-841 行）
- **改动**：把 `res => res.json()` 换成先判 `res.ok`：
  ```js
  .then(async (res) => {
    const data = await res.json().catch(() => ({}));
    if (!res.ok) return { error: data.detail || data.error || `请求失败（HTTP ${res.status}）` };
    return data;
  })
  ```
  `render()` 无需改动（它已经认 `data.error`）。同时把 852 行后 `Notifications.error(data.error)` 的逻辑保持不变。
- **验收**：
  ```bash
  # 需要服务在跑（起服务属于 node-fleet，见 A7 备注）
  curl -s -X POST localhost:8001/api/circle -H 'Content-Type: application/json' -d '{"x0":0,"y0":0,"r":-1}'
  # 期望: {"detail":"圆的半径 r 必须大于 0"}
  ```
  浏览器里把半径填 `-1` → 应出现**红色通知 + 指标区/步骤区红色错误文案**，且**不再出现**"计算完成 ✓"。
- **风险/回滚**：只影响错误分支；`git checkout -- frontend/js/app.js`。

### A3 — Figure 泄漏（STATUS P0-3）

- **文件**：`quadratic.py`、`circle.py`、`inverse.py`、`trigonometric.py`、`exponential.py`、`projection.py`
- **改动**：每个 `calculate_and_plot` 里
  ```python
  fig = None
  try:
      ...
      fig, ax = plt.subplots(...)   # 原样
      ...
      return {...}
  except Exception as e:
      return {"error": ...}
  finally:
      if fig is not None:
          plt.close(fig)
  ```
  并删掉原有的 `plt.close(fig)`（避免重复；重复调用本身无害，但留着会让人以为已处理）。
- **验收**：
  ```bash
  ./.venv/bin/python - <<'PY'
  import matplotlib; matplotlib.use('Agg')
  import matplotlib.pyplot as plt
  from backend.projection import ProjectionModule
  p = ProjectionModule()
  before = len(plt.get_fignums())
  for _ in range(20):
      p.calculate_and_plot('cube')
  print("正常路径残留:", len(plt.get_fignums()) - before)   # 期望 0
  # 强制异常路径：传一个会让绘制炸掉的 shape 走不到绘制，改为直接 monkeypatch savefig
  import backend.projection as m
  orig = plt.savefig
  plt.savefig = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("boom"))
  r = p.calculate_and_plot('cube')
  plt.savefig = orig
  print("异常返回:", r.get("error", "")[:20], "残留:", len(plt.get_fignums()) - before)  # 期望 0
  PY
  ```
  两次残留都必须是 0（改之前第二次会是 1）。
- **风险/回滚**：`plt.close` 是幂等的，风险低。

### A4 — 三角函数分数输入（STATUS P1-4）

- **文件**：`frontend/js/app.js`（把 `parseFraction` 暴露到 API 返回值，约 244-251 行 + 405 行起的 return 对象）、`frontend/js/modules/trigonometric.js`（42-49 行）
- **改动**：
  1. `app.js` 的 return 对象里加 `parseFraction,`（或加 `parseNumber` 别名）；
  2. `trigonometric.js` 的 `buildRequestBody` 改用 `MathModules.parseFraction(...)` 处理 `A` / `omega` / `phi`。
- **验收**：A 填 `1/2`、ω 填 `2`、φ 填 `0` → 请求体应为 `{"func":"sin","A":0.5,"omega":2,"phi":0}`（浏览器 Network 面板或临时 `console.log`），图像振幅为 0.5；改之前是 1。
- **风险/回滚**：`parseFraction` 已存在且被其余 4 个数值模块使用，复用即可。

### A5 — `basis_coordinates` 允许空 target（STATUS P1-5）

- **文件**：`frontend/js/app.js`（`validateInput` 的 `isVector` 分支，147-153 行）、`frontend/js/modules/la_space.js`（18 行）
- **改动**：
  1. 在 `la_space.js` 的 target input 上加 `optional: true`；
  2. `validateInput` 里 `if (isMatrix || isVector)` 之前插入：
     ```js
     if (inp && inp.optional && !inputEl.value.trim()) { this._setSuccess(inputEl); return true; }
     ```
  3. `buildRequestBody` 已把 `vector` 原文透传，空串会传 `""`，后端 `la_space.py:29` 已兼容。
- **验收**：target 留空 → 能发出请求，指标区显示 `dim = 2`、`基：α1, α2`、`坐标：-`（`coords` 为 null）；填 `3, 4` 时坐标显示 `(3, 4)`。
- **风险/回滚**：`optional` 是新增字段，不影响其它模块。

### A6 — 输入上限与数值守卫（STATUS P1-7）

- **文件**：`backend/main.py`（各 `*Request` 模型）、`backend/la_utils.py`（`parse_matrix`/`parse_vector`/`parse_vectors`）
- **改动**：
  1. `_la_result` 之前加统一守卫函数：
     ```python
     MAX_CELLS = 100          # 矩阵元素总数上限
     MAX_VECTORS = 10         # 向量组个数上限
     def _guard_matrix(M, name="矩阵"):
         if M.rows * M.cols > MAX_CELLS:
             raise ValueError(f"{name}过大：{M.rows}×{M.cols}，上限 {MAX_CELLS} 个元素")
         return M
     ```
     在 `parse_matrix` 返回前、`parse_vectors` 累加后调用（放 `la_utils` 内最省事，异常会被各模块 `except` 转成 `{"error":...}`）。
  2. 数值模型加约束：`a: float = Field(..., ge=-1e6, le=1e6)`，并在几何端点开头加
     ```python
     if not all(math.isfinite(v) for v in (req.a, req.b, req.c)): raise HTTPException(400, "参数必须是有限数值")
     ```
  3. `exponential._format_value_smart` 的 `int(val)` 前加 `if not math.isfinite(val): return str(val)`。
- **验收**：
  ```bash
  curl -s -X POST localhost:8001/api/la/matrix_rank -H 'Content-Type: application/json' \
       -d '{"matrix":"'$(python3 -c "print(';'.join([' '.join(['1']*20)]*20))")'"}'
  # 期望: 400 + {"detail":"矩阵过大：20×20，上限 100 个元素"}，且服务响应时间 < 1s
  curl -s -X POST localhost:8001/api/exponential -H 'Content-Type: application/json' -d '{"a":Infinity,"b":1}'
  # 期望: 400 参数必须是有限数值（不是 500）
  ```
- **风险/回滚**：上限值可能挡住"教学用的大矩阵"，先取 100 元素、需要时调 `MAX_CELLS` 常量即可。

### A7 — 计算移出事件循环（STATUS P1-6）

- **文件**：`backend/main.py`
- **改动**：25 个端点把 `async def` 改成 `def`（FastAPI 会自动放进线程池）。`read_index` / `health_check` 保持 `async`（纯 IO/常量）。
- **验收**：起服务后并发压一下——
  ```bash
  ./.venv/bin/python - <<'PY'
  import time, threading, json, urllib.request
  def hit(path, body):
      req=urllib.request.Request("http://127.0.0.1:8001"+path, data=json.dumps(body).encode(),
                                 headers={"Content-Type":"application/json"})
      t=time.time(); urllib.request.urlopen(req).read(); return time.time()-t
  slow = {"a":2,"b":1}                                  # exponential，绘图相对慢
  ts=[]; ths=[threading.Thread(target=lambda: ts.append(hit("/api/exponential", slow))) for _ in range(4)]
  [t.start() for t in ths]; [t.join() for t in ths]
  print("4 并发耗时:", round(sum(ts),2), "单次均值:", round(sum(ts)/4,2))
  PY
  ```
  改前 4 个请求的**总耗时 ≈ 4×单次**（串行）；改后总耗时应明显小于 4×单次（并行，受 GIL 限制但 matplotlib 释放 GIL）。
  这条我建议**和 B1 的 smoke 一起做**，有基线才能对比。
- **风险/回滚**：`def` 端点在任何 FastAPI 版本都支持，回滚即改回 `async def`。
- **注意**：起服务 / systemd 归 node-fleet；本地临时 `uvicorn` 我为验收起、用完即停，起之前跟他说一声。

### A8 — 统一错误状态码（STATUS P2-12）

- **文件**：`backend/main.py`
- **改动**：
  - `process_quadratic` / `process_exponential` / `process_trigonometric` 的 `500` → `400`（都属于"用户参数导致"，模块内部异常应另判）；
  - `process_inverse` 补 `if "error" in result: raise HTTPException(400, result["error"])`（188-192 行）；
  - 需要区分真正的内部错误时，在模块 `except` 里返回 `{"error": ..., "internal": True}`，路由看到 `internal` 才用 500。第一步可以先全部 400，别过度设计。
- **验收**：对上表 4 组各打一次错误请求，全部 `400`，body 统一 `{"detail": ...}`。

---

## 3. 批次 B：本周做（P1/P2，加测试 + 修数学边界）

### B1 — 最小测试集（STATUS D1）

- **新建**：`tests/test_smoke.py`（+ `tests/__init__.py` 不需要，pytest 自动发现）、`pytest.ini`
- **依赖**：需要 `pytest`（**装包归 node-fleet 工单**，或他同意我在 `.venv` 里 `pip install pytest`）。
- **覆盖**：25 个模块各 1 正例 + 1 负例，直接调类方法（不走 HTTP，先保证数学正确）；再加 6 条 HTTP 层用例（TestClient）覆盖错误契约与状态码。
  正面样例建议直接沿用前端 `defaultValue`（`frontend/js/modules/*.js` 里的 `defaultValue`），保证"打开页面点计算就能过"。
  ```python
  # tests/test_smoke.py 片段
  from backend.la_basic import LinearAlgebraBasicModule
  def test_matrix_mul_ok():
      r = LinearAlgebraBasicModule().matrix_mul("1 2; 3 4", "5 6; 7 8")
      assert "error" not in r and r["matrix"] == [["19","22"],["43","50"]]
  def test_matrix_mul_shape_error():
      r = LinearAlgebraBasicModule().matrix_mul("1 2 3", "1 2")
      assert "error" in r and "列数" in r["error"]
  ```
- **验收**：`./.venv/bin/python -m pytest tests -q` → 全绿；故意把 `matrix_mul` 的 `A.cols != B.rows` 改坏 → 对应用例必须变红。
- **风险/回滚**：纯新增文件，零风险。

### B2 — `_lagrange_reduce` 零主元兜底（STATUS P2-8）

- **文件**：`backend/la_quadratic_form.py:21-46`
- **改动**：2×2 变换后若 `B[k,k] == 0`（即 `B[j,j] == -2·B[k,j]`），不要 `break` 出去除零，而是：换下一个 `j` 继续试；所有 `j` 都失败则跳过该 `k`（该变量已在标准形中消掉），并在 `steps` 里记一句"第 k 个平方项系数为 0，跳过"。
- **验收**：`A = [[0,1],[1,-2]]` → 返回 `standard_form` 不报错，且 `Pᵀ A P == D` 成立：
  ```bash
  ./.venv/bin/python - <<'PY'
  from sympy import Matrix
  from backend.la_quadratic_form import LinearAlgebraQuadraticFormModule as M
  for txt in ["0 1; 1 -2", "0 1; 1 0", "2 1; 1 3"]:
      r = M().quadratic_form_standardize(txt)
      print(txt, "->", r.get("standard_form") or r.get("error"))
  PY
  ```
  三条都要给出标准形（第三条为 `2y1²+…`），且不出现 `division by zero`。

### B3 — `change_of_basis` 方阵校验（STATUS P2-9）

- **文件**：`backend/la_space.py:54-66`
- **改动**：`if A.rows != A.cols or B.rows != B.cols: return {"error": "两组基必须各含 n 个 n 维向量（当前 A 为 r×c）"}`，放在 `det()` 之前。
- **验收**：`basis1 = "1 0 0\n0 1 0"`（3×2）→ 返回友好错误而非 `基变换失败: …`。

### B4 — 路由收口 + `/health` 自动化（STATUS P2-10）

- **文件**：`backend/main.py`、`frontend/js/modules/{quadratic,circle,inverse,trigonometric,exponential,projection}.js`
- **改动**：
  1. 6 个前端模块的 `apiEndpoint` 改为 `/api/geo/<name>`；
  2. 后端保留旧路由一版（一个发布周期），加注释 `# 兼容旧书签，下个版本移除`；
  3. `health_check()` 改为从 `MODULES` 清单常量生成，该常量同时用于注册路由（或至少与路由表一致）。
- **验收**：浏览器全 6 个几何模块计算正常（Network 里是 `/api/geo/*`）；`curl localhost:8001/health` 的 `modules` 长度 = 25 且与前端 `MathModules.getModules().length` 一致。
- **风险**：改路径会影响任何硬编码旧路径的脚本（当前仓库内无，仅 11 个 js 文件，已全查）。

### B5 — 锁依赖 + README（STATUS D5/P3-15）

- **文件**：`requirements.txt`（改成带 `==` 版本，或新增 `requirements.lock` 由 `pip freeze` 生成）、新建 `README.md`（启动命令、目录说明、如何加模块 → 指向 `ARCHITECTURE.md §9`）。
- **验收**：新建一个干净 venv 按 README 能起来（这一步要 node-fleet 或他手动验证，我本机不装包）。

---

## 4. 批次 C：结构债（P3，收益大但不急）

### C1 — 抽公共绘图层（STATUS P3-13）

- **新建**：`backend/plot_utils.py`
- **内容**：`smart_number(x)`（统一成 `la_utils.fmt` 的行为）、`decorate_axes(ax, xmin, xmax, ymin, ymax, equal=True)`（隐藏 spine + 箭头 + x/y/O + grid）、`fig_to_svg(fig) -> str`（含 `finally: close`）。
- **改动**：6 个几何模块删除各自的 `_format_value_smart` 与坐标轴代码，改为 import。
- **验收**：
  1. B1 测试全绿（这是重构的唯一保险）；
  2. 6 个模块对同一组数字的显示一致（如 `1/3` 全部显示 `1/3`，不再有模块显示 `0.3333`）；
  3. 各模块 SVG 里仍有 `x`/`y`/`O` 标注。
- **风险**：`nsimplify` 与 `Rational(str(round()))` 行为不同，统一后个别旧用例的显示会变——预期内，但要逐个模块目视一次。

### C2 — 文案编号修正（STATUS P3-14）

- **文件**：`backend/la_vectors.py:63,69`（两个 `4.`）、`backend/la_echelon.py:75-110`（无解分支编号）。
- **验收**：线性相关用例的 `steps` 编号严格 1,2,3,4 递增。

### C3 — 清理（STATUS §2）

- 删 `backend/quadratic.py.bak`、`frontend/index.html.bak`、`backend/__pycache__/`（含 3.12 的 pyc）；
- 删 `.venv-py312.bak/`（300MB，**破坏性 → node-fleet 工单 + `--triage`**）；
- `requirements.txt` 去掉未使用的 `python-multipart`、`jinja2`（确认后再删）。

---

## 5. 批次 F：需求文档欠的功能（`docs/update_260818.md` 未实现项）

> 这几条是文档明确要求、代码没做的。做之前先确认**是否仍然要做**——需求文档还是"待评审"状态的草案。

### F1 — 初等变换的逐步过程（需求 §4.2）

- **文件**：`backend/la_echelon.py:elementary_transform`、`frontend/js/modules/la_echelon.js`
- **做法**：自己写高斯消元循环（不用 `A.rref()` 一步到位），每步记录 `{op, desc, matrix}`；返回 `steps`（文字）+ 新增 `matrices: [{label, matrix}]`，前端在步骤区按顺序渲染小矩阵。
- **验收**：`1 2 3; 4 5 6` 至少产出 4 个中间矩阵，最后一个是 `rref`；前端能滚动看到每一步。
- **注意**：这是**唯一会导致"结果矩阵变了"的功能改动**（手写消元与 sympy 的选主元策略可能不同），必须 B1 测试先到位。

### F2 — 求逆的分步消元（需求 §4.1）

- **文件**：`backend/la_basic.py:matrix_inverse`
- **做法**：`[A|E]` 做行变换到 `[E|A⁻¹]`，每步记一条；保留现有 `det` 判定。
- **验收**：`3×3` 可逆矩阵输出 ≥ 6 步，最后一步矩阵等于 `A.inv()`（逐元素比对）。

### F3 — Gram–Schmidt（需求 §4.4）

- **文件**：`backend/la_quadratic_form.py` 新增方法 + `main.py` 新端点 `/api/la/gram_schmidt` + 新前端模块（或挂到 `inner_product` 里作为可选输入）。
- **建议**：**新增独立模块** `gram_schmidt`，与现有"内积"解耦；输入向量组，输出正交组 + 单位化组 + 每一步投影。
- **验收**：`(1,1,0),(1,0,1)` → 正交组两两内积为 0（测试里断言）。

### F4 — 矩阵维度选择器（需求 §5.3）

- **文件**：`frontend/js/app.js`（`init()` 里 `type: 'matrix'` 分支）、`frontend/css/main.css`
- **做法**：textarea 上方加两个 number 输入（行/列），改变时重排默认值；不改请求体（仍是文本）。
- **验收**：改成 3×3 后 textarea 自动出现 3 行 3 列占位；后端解析无变化。

### F5 — 线性变换的"规则输入"（需求 §4.5）

- 文档写"变换规则/作用矩阵"，当前只接受矩阵。建议**先不做**：让中学生手写变换规则文本，解析器的复杂度远超收益；把文档这条降级为"仅矩阵表示"更合理。**需要他拍板。**

---

## 6. 批次 G：工程运维

### G1 — 建远端仓库 + 提交粒度

- 当前 `master` 无 upstream，2 个提交。建议：建私有远端 → push → 后续按 A1/A2/A3… 一条提交一个修复。
- **需要他提供托管位置与凭据**，我不碰凭据。

### G2 — 服务化（node-fleet 工单）

- systemd unit（`uvicorn backend.main:app --host 0.0.0.0 --port 8001`，`Restart=always`，`WorkingDirectory=/home/gary/project/math_helper`，`Environment=MPLBACKEND=Agg`）+ 可选 nginx 反代。
- **属于系统层 → 工单**，且首次部署要 `--triage` 等他 promote（会占端口、可能开机自启）。

---

## 7. 建议执行顺序（一条直线）

```
A1 → A2 → A3 → A8            （半天，纯修错，肉眼可验）
      ↓
B1（先立测试网）→ A4 → A5 → A6 → A7   （一天，有测试兜底再动行为）
      ↓
B2 → B3 → B4 → B5            （一天）
      ↓
C1 → C2 → C3                 （两天，C1 是重构，必须 B1 全绿）
      ↓
F1 → F2 → F3 → F4            （按他确认的需求排期；F5 待拍板）
      ↓
G1 → G2                      （收尾：远端 + 服务化）
```

**为什么 A8 放在 A2 之前/同时**：错误契约统一后，状态码才有意义；否则前端把 500 显示成"计算完成"，你调不出问题。

---

## 8. 我不做的事（等他拍板）

1. **不改任何源码**——现在就能改，但按他要求先给清单。
2. **不装包**（pytest 需要他同意或走工单）。
3. **不起服务**（`uvicorn` 与 systemd 都要他同意；验收要用到临时服务时我先说）。
4. **不删** `.venv-py312.bak`（300MB）与任何 `.bak`。
5. **不动** `docs/update_260818.md`（需求草案，保留原样作为对照）。
6. **F5**（线性变换规则输入）建议不做，等他决定。
