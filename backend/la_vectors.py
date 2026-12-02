"""
矩阵与线性代数 — 模块三：向量组计算
=====================================
包含：线性组合、线性相关性、向量组的秩、向量空间
"""
from typing import Dict
from sympy import Matrix, linsolve, EmptySet
from backend.la_utils import parse_vector, parse_vectors, fmt, matrix_to_list


class LinearAlgebraVectorsModule:

    # ----------------------------------------------------------------
    # ① 向量组的线性组合：β 能否由 α₁…αₙ 线性表出
    # ----------------------------------------------------------------
    def linear_combination(self, vectors_text: str, target_text: str) -> Dict:
        try:
            vecs = parse_vectors(vectors_text)
            beta = parse_vector(target_text)
            n = len(vecs)
            A = Matrix.hstack(*vecs)
            if beta.rows != A.rows:
                return {"error": f"目标向量维数({beta.rows})与向量组维数({A.rows})不一致"}
            sol = linsolve((A, beta))
            steps = [
                f"1. 设 β = c₁α₁ + c₂α₂ + … + c{n}α{n}，即解线性方程组 A·c = β。",
                f"2. 系数矩阵 A 由 {n} 个列向量组成（{A.rows}×{A.cols}）。",
            ]
            if sol is EmptySet:
                steps.append("3. 方程组无解，故 β 不能由该向量组线性表出。")
                return {"operation": "线性组合判定（不能表出）", "matrix": matrix_to_list(A), "result": "不能线性表出", "steps": steps}
            sol_list = list(sol)
            c = sol_list[0]
            steps.append("3. 方程组有解，故 β 能由该向量组线性表出。")
            steps.append("4. 一组组合系数为：")
            for i, ci in enumerate(c):
                steps.append(f"   c{i+1} = {fmt(ci)}")
            steps.append("5. 验证：β = " + " + ".join(f"({fmt(ci)})·α{i+1}" for i, ci in enumerate(c)))
            return {"operation": "线性组合判定（能表出）", "matrix": matrix_to_list(A), "coeffs": [fmt(ci) for ci in c], "result": "能线性表出", "steps": steps}
        except Exception as e:
            return {"error": f"线性组合计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ② 线性相关性
    # ----------------------------------------------------------------
    def linear_dependence(self, vectors_text: str) -> Dict:
        try:
            vecs = parse_vectors(vectors_text)
            n = len(vecs)
            A = Matrix.hstack(*vecs)
            r = A.rank()
            rref, pivots = A.rref()
            steps = [
                f"1. 将 {n} 个向量按列组成矩阵 A（{A.rows}×{A.cols}）。",
                f"2. 计算秩 r(A) = {r}。",
            ]
            if r < n:
                steps.append(f"3. 因为 r(A) = {r} < 向量个数 {n}，向量组线性相关。")
                ns = A.nullspace()
                if ns:
                    v = ns[0]
                    terms = [f"({fmt(v[i])})α{i+1}" for i in range(n) if v[i] != 0]
                    steps.append("4. 存在非平凡线性关系：")
                    steps.append("   " + " + ".join(terms) + " = 0")
                    steps.append(f"5. 极大无关组为：{', '.join('α'+str(p+1) for p in pivots)}（按列主元）。")
                else:
                    steps.append(f"4. 极大无关组为：{', '.join('α'+str(p+1) for p in pivots)}（按列主元）。")
                result = "线性相关"
            else:
                steps.append(f"3. 因为 r(A) = {r} = 向量个数 {n}，向量组线性无关。")
                steps.append(f"4. 极大无关组为：{', '.join('α'+str(p+1) for p in pivots)}（按列主元）。")
                result = "线性无关"
            return {"operation": f"线性相关性判定（{result}）", "matrix": matrix_to_list(A), "result": result, "rank": r, "steps": steps}
        except Exception as e:
            return {"error": f"线性相关性判定失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ③ 向量组的秩
    # ----------------------------------------------------------------
    def vector_rank(self, vectors_text: str) -> Dict:
        try:
            vecs = parse_vectors(vectors_text)
            n = len(vecs)
            A = Matrix.hstack(*vecs)
            r = A.rank()
            rref, pivots = A.rref()
            steps = [
                f"1. 将 {n} 个向量按列组成矩阵 A（{A.rows}×{A.cols}）。",
                "2. 化行最简形，统计主元列（非零行）个数。",
                f"3. 主元列：{', '.join(str(p+1) for p in pivots)}，共 {len(pivots)} 个。",
                f"4. 向量组的秩 = 矩阵的秩 = {r}。",
            ]
            return {"operation": f"向量组的秩 = {r}", "matrix": matrix_to_list(rref), "rank": r, "steps": steps}
        except Exception as e:
            return {"error": f"求向量组秩失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ④ 向量空间（子空间、基与维数）
    # ----------------------------------------------------------------
    def vector_space(self, vectors_text: str) -> Dict:
        try:
            vecs = parse_vectors(vectors_text)
            n = len(vecs)
            A = Matrix.hstack(*vecs)
            r = A.rank()
            rref, pivots = A.rref()
            steps = [
                f"1. 给定 {n} 个向量张成的集合 W = span(α₁, …, α{n})。",
                "2. 由于 W 对加法和数乘封闭，它构成一个向量空间（子空间）。",
                f"3. 求基：将向量按列组成矩阵 A（{A.rows}×{A.cols}），r(A) = {r}。",
                f"4. 维数 dim(W) = r(A) = {r}。",
                f"5. 一组基为：{', '.join('α'+str(p+1) for p in pivots)}。",
            ]
            return {"operation": f"向量空间（dim = {r}）", "matrix": matrix_to_list(A), "dim": r, "basis": [f"α{p+1}" for p in pivots], "steps": steps}
        except Exception as e:
            return {"error": f"向量空间计算失败: {str(e)}"}
