#!/usr/bin/env python
"""模块级断言：不依赖 HTTP 服务，只用已装依赖。

用法： .venv/bin/python scripts/verify_module.py
退出码 0 = 全过。
覆盖：circle 负圆心 / 复数交点、六模块出图、P0-3 Figure 泄漏。
"""
import contextlib
import io
import os
import sys

# 从 scripts/ 运行时，把项目根加进 sys.path，才能 import backend.*
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from backend.circle import CircleModule
from backend.quadratic import QuadraticModule
from backend.projection import ProjectionModule
from backend.trigonometric import TrigonometricModule
from backend.exponential import ExponentialModule
from backend.inverse import InverseModule

FAILS = []


def check(name, cond, detail=""):
    if cond:
        print(f"  OK   {name}")
    else:
        print(f"  FAIL {name}  {detail}")
        FAILS.append(name)


def steps_text(result):
    return " ".join(result.get("steps") or [])


# ---- 1. 圆：负圆心（3c0a1ce 回归锚点）----
r = CircleModule().calculate_and_plot(-2.0, -3.0, 2.0)
check("circle 负圆心方程 = (x + 2)\u00b2 + (y + 3)\u00b2 = 4",
      r.get("equation") == "(x + 2)\u00b2 + (y + 3)\u00b2 = 4", r.get("equation"))
t = steps_text(r)
check("circle 负圆心 x 轴无交点", "令 y=0，得与 X 轴交点：无交点" in t, t[:160])
check("circle 负圆心 y 轴切于 (0, -3)", "令 x=0，得与 Y 轴交点：(0, -3)" in t, t[:160])
check("circle 负圆心出图", "<svg" in (r.get("plot_svg") or ""))

# ---- 2. 圆：无实数交点时不得把复数根当交点 ----
r2 = CircleModule().calculate_and_plot(0.0, 5.0, 1.0)
t2 = steps_text(r2)
check("circle 无实数交点时不出现 I（虚数单位）", "I" not in t2,
      [s for s in (r2.get("steps") or []) if "交点" in s])

# ---- 3. 六个模块成功路径都出图 ----
cases = [
    ("quadratic",     QuadraticModule(),     lambda m: m.solve_and_plot(1.0, -2.0, 1.0)),
    ("projection",    ProjectionModule(),    lambda m: m.calculate_and_plot("cube")),
    ("trigonometric", TrigonometricModule(), lambda m: m.calculate_and_plot("sin", 1.0, 1.0, 0.0)),
    ("exponential",   ExponentialModule(),   lambda m: m.calculate_and_plot(2.0, 1.0)),
    ("inverse",       InverseModule(),       lambda m: m.calculate_and_plot(2.0)),
]
for name, mod, call in cases:
    res = call(mod)
    check(f"{name} 出图", "<svg" in (res.get("plot_svg") or ""), str(res)[:120])

# ---- 4. P0-3：异常路径与成功路径都不得留下 Figure ----
def boom(*a, **k):
    raise RuntimeError("injected at savefig")


leak_cases = [("circle", CircleModule(), lambda m: m.calculate_and_plot(0.0, 0.0, 3.0))] + cases
for name, mod, call in leak_cases:
    plt.close("all")
    orig = plt.savefig
    plt.savefig = boom
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            for _ in range(5):
                call(mod)
    finally:
        plt.savefig = orig
    n_err = len(plt.get_fignums())
    plt.close("all")
    with contextlib.redirect_stdout(io.StringIO()):
        for _ in range(5):
            call(mod)
    n_ok = len(plt.get_fignums())
    plt.close("all")
    check(f"{name} 异常路径无 Figure 残留", n_err == 0, f"残留 {n_err}")
    check(f"{name} 成功路径无 Figure 残留", n_ok == 0, f"残留 {n_ok}")

print()
if FAILS:
    print(f"FAILED {len(FAILS)} 项: {FAILS}")
    sys.exit(1)
print("ALL PASS（模块级）")
