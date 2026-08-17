"""
矩阵与线性代数 — 模块二：初等变换、秩与线性方程组
=====================================================
包含：初等变换（行阶梯形/最简形）、矩阵的秩、线性方程组求解
"""
from typing import Dict
from sympy import Matrix, linsolve, EmptySet
from backend.la_utils import parse_matrix, parse_vector, fmt, matrix_to_list, vector_to_list


class LinearAlgebraEchelonModule:

    # ----------------------------------------------------------------
    # ① 初等变换（化行阶梯形 / 最简形）
    # ----------------------------------------------------------------
    def elementary_transform(self, A_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            rref, pivots = A.rref()
            echelon = A.echelon_form()
            steps = [
                "1. 初等行变换包括三种：交换两行、某行乘以非零常数、某行的 k 倍加到另一行。",
                f"2. 对矩阵 A（{A.rows}×{A.cols}）实施初等行变换。",
                "3. 先化为行阶梯形矩阵（每行首个非零元下方全为 0）。",
                f"4. 行阶梯形的主元列（从 1 开始计数）：{', '.join(str(p+1) for p in pivots) if pivots else '无'}。",
                "5. 继续化为行最简形（主元为 1，且主元所在列其余元素为 0）。",
            ]
            return {
                "operation": f"初等变换（{A.rows}×{A.cols}）",
                "matrix": matrix_to_list(rref),
                "echelon_matrix": matrix_to_list(echelon),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"初等变换计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ② 矩阵的秩 r(A)
    # ----------------------------------------------------------------
    def matrix_rank(self, A_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            r = A.rank()
            echelon = A.echelon_form()
            steps = [
                "1. 矩阵的秩 = 化行阶梯形后非零行的个数。",
                f"2. 对矩阵 A（{A.rows}×{A.cols}）实施初等行变换。",
                "3. 化行阶梯形，统计非零行。",
                f"4. 非零行共有 {r} 行，故秩 r(A) = {r}。",
            ]
            return {"operation": f"矩阵的秩 r(A) = {r}", "matrix": matrix_to_list(echelon), "rank": r, "steps": steps}
        except Exception as e:
            return {"error": f"求秩失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ③ 线性方程组求解 AX = b
    # ----------------------------------------------------------------
    def linear_system(self, A_text: str, b_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            b = parse_vector(b_text)
            if b.rows != A.rows:
                return {"error": f"常数列 b 的维数({b.rows})必须等于系数矩阵 A 的行数({A.rows})"}

            rA = A.rank()
            aug = A.row_join(b)
            rAug = aug.rank()
            n = A.cols  # 未知数个数

            steps = [
                f"1. 方程组 AX = b，其中 A 为 {A.rows}×{A.cols} 系数矩阵，b 为 {b.rows} 维常数列。",
                f"2. 构造增广矩阵 (A|b)，计算秩：r(A) = {rA}，r(A|b) = {rAug}。",
            ]

            if rA < rAug:
                steps.append("3. 因为 r(A) < r(A|b)，由判定定理，方程组无解。")
                return {"operation": "线性方程组求解（无解）", "matrix": matrix_to_list(A), "solution_type": "无解", "steps": steps}

            sol = linsolve((A, b))
            if sol is EmptySet:
                steps.append("3. 解集为空，方程组无解。")
                return {"operation": "线性方程组求解（无解）", "matrix": matrix_to_list(A), "solution_type": "无解", "steps": steps}

            sol_list = list(sol)
            x = Matrix(list(sol_list[0]))

            if rA == n:
                steps.append(f"3. 因为 r(A) = r(A|b) = {rA} = 未知数个数 {n}，方程组有唯一解。")
                steps.append("4. 解得：")
                for i in range(x.rows):
                    steps.append(f"   x{i+1} = {fmt(x[i])}")
                return {
                    "operation": "线性方程组求解（唯一解）",
                    "matrix": matrix_to_list(A),
                    "solution_type": "唯一解",
                    "solution": vector_to_list(x),
                    "steps": steps,
                }

            # 无穷多解
            steps.append(f"3. 因为 r(A) = r(A|b) = {rA} < 未知数个数 {n}，方程组有无穷多解。")
            steps.append("4. 通解（含自由变量 t）：")
            for i in range(x.rows):
                steps.append(f"   x{i+1} = {fmt(x[i])}")
            return {
                "operation": "线性方程组求解（无穷多解）",
                "matrix": matrix_to_list(A),
                "solution_type": "无穷多解",
                "solution_text": ", ".join(f"x{i+1} = {fmt(x[i])}" for i in range(x.rows)),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"方程组求解失败: {str(e)}"}
