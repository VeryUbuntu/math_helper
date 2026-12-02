# 中学数学学习助手（math_helper）

一个面向**中学数学学习**的交互式工具：输入参数，即可获得**精确计算、分步演绎与 SVG 图像**。

采用两级学科标签组织内容，覆盖解析几何与函数、初中代数、矩阵与线性代数等 **35 个计算模块**。

## ✨ 功能特性

- **两级学科标签**：一级学科（解析几何与函数 / 矩阵与线性代数 / 微积分预留）+ 二级功能模块
- **精确计算**：基于 SymPy，分数、根式、矩阵等都以精确形式显示，不出现浮点误差
- **分步演绎**：每个模块给出详细解题步骤
- **交互绘图**：matplotlib 后端渲染 SVG，前端支持滚轮缩放与拖拽漫游
- **学习区**：每个模块配有「深度研讨 / 进阶学习 / 高级思维扩展」内容卡片
- **体验细节**：暗色模式、通知系统、输入校验、学科记忆（localStorage）

## 🧭 已支持模块

### 解析几何与函数（16）

| 分类 | 模块 |
|---|---|
| 几何与函数 | 二次函数、圆、反比例函数、三角函数、指数函数、投影与视图 |
| 初中代数 | 整式与因式分解、分式与分式方程、二次根式、一元一次方程、二元一次方程组、一元一次不等式（组） |
| 初中函数与几何 | 一次函数、平面直角坐标系、锐角三角函数、弧长与扇形 |

### 矩阵与线性代数（19）

- **矩阵基本运算**：矩阵加法、矩阵数乘、矩阵乘法、求逆矩阵
- **初等变换与方程组**：初等变换、矩阵的秩、线性方程组求解
- **向量组**：线性组合、线性相关性、向量组的秩、向量空间
- **相似矩阵与二次型**：内积、特征值与特征向量、相似对角化、配方法化标准形、正定判定
- **线性空间**：基与坐标、基变换、线性变换

### 微积分（预留，建设中）

## 🛠 技术栈

| 层 | 技术 |
|---|---|
| Web 框架 | FastAPI + uvicorn |
| 符号计算 | SymPy |
| 数值 / 绘图 | NumPy + matplotlib（后端 Agg，输出 SVG） |
| 校验 | pydantic |
| 前端 | 原生 HTML / CSS / JS + MathJax（无打包器、无框架） |

## 🚀 快速开始

```bash
# 1. 创建并激活虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 2. 安装依赖（二选一）
pip install -r requirements.lock   # 锁定版本，推荐
# 或 pip install -r requirements.txt

# 3. 启动服务
uvicorn backend.main:app --host 0.0.0.0 --port 8001

# 4. 浏览器打开
# http://localhost:8001
```

## ✅ 验证

```bash
# 模块级断言（不需要服务）
.venv/bin/python scripts/verify_module.py

# HTTP 契约回归（需要服务已启动）
BASE=http://127.0.0.1:8001 bash scripts/verify.sh
```

## 📁 目录结构

```
math_helper/
├── backend/            # FastAPI 后端 + 各数学模块
│   ├── main.py         # 路由、请求模型、模块实例
│   ├── algebra_utils.py# 初中代数公共工具（表达式解析/格式化/绘图）
│   └── ...
├── frontend/           # 原生前端
│   ├── index.html
│   ├── css/main.css
│   └── js/
│       ├── app.js      # MathModules 核心引擎
│       └── modules/    # 各模块注册文件
├── scripts/            # 验证脚本
├── docs/               # 架构 / 现状 / 待办 / 交接记录
├── requirements.txt    # 依赖声明
└── requirements.lock   # 锁定版本
```

## 📚 文档

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — 架构说明
- [`docs/STATUS.md`](docs/STATUS.md) — 代码现状与技术债
- [`docs/TASKS.md`](docs/TASKS.md) — 开发清单
- [`docs/HANDOFF.md`](docs/HANDOFF.md) — 交接记录（续接开发先读它）
- [`docs/update_260818.md`](docs/update_260818.md) — 平台化升级需求草案
