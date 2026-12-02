"""
矩阵与线性代数 — 模块五：线性空间
===================================
包含：维数/基与坐标、基变换与坐标变换、线性变换
"""
from typing import Dict
from sympy import Matrix, linsolve, EmptySet
from backend.la_utils import parse_matrix, parse_vector, parse_vectors, fmt, matrix_to_list, vector_to_list


class LinearAlgebraSpaceModule:

    # ----------------------------------------------------------------
    # ① 维数、基与坐标
    # ----------------------------------------------------------------
    def basis_coordinates(self, vectors_text: str, target_text: str = "") -> Dict:
        try:
            vecs = parse_vectors(vectors_text)
            A = Matrix.hstack(*vecs)
            r = A.rank()
            rref, pivots = A.rref()
            basis_idx = list(pivots)
            steps = [
                f"1. 将向量组按列组成矩阵 A（{A.rows}×{A.cols}）。",
                f"2. 化行最简形，主元列为 {', '.join(str(p+1) for p in basis_idx)}。",
                f"3. 因此向量组张成空间的维数 dim = {r}，一组基为 {', '.join('α'+str(p+1) for p in basis_idx)}。",
            ]
            coords = None
            if target_text and target_text.strip():
                beta = parse_vector(target_text)
                B = Matrix.hstack(*[vecs[i] for i in basis_idx])
                sol = linsolve((B, beta))
                if sol is EmptySet:
                    steps.append("4. 目标向量 β 不在该空间中，无法求坐标。")
                else:
                    c = list(sol)[0]
                    coords = [fmt(ci) for ci in c]
                    steps.append("4. 目标向量 β 在基下的坐标为：")
                    steps.append("   (" + ", ".join(coords) + ")")
            return {
                "operation": f"维数、基与坐标（dim = {r}）",
                "matrix": matrix_to_list(A),
                "dim": r,
                "basis": [f"α{p+1}" for p in basis_idx],
                "coords": coords,
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"求基与坐标失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ② 基变换与坐标变换
    # ----------------------------------------------------------------
    def change_of_basis(self, basis1_text: str, basis2_text: str) -> Dict:
        try:
            vecs1 = parse_vectors(basis1_text)
            vecs2 = parse_vectors(basis2_text)
            A = Matrix.hstack(*vecs1)
            B = Matrix.hstack(*vecs2)
            if A.shape != B.shape:
                return {"error": f"两组基的维数必须一致：基(Ⅰ)为 {A.shape}，基(Ⅱ)为 {B.shape}"}
            if A.rows != A.cols or B.rows != B.cols:
                return {"error": f"基必须由 n 个 n 维向量构成（方阵）：基(Ⅰ)为 {A.shape}，基(Ⅱ)为 {B.shape}"}
            if A.det() == 0:
                return {"error": "基(Ⅰ) 的向量线性相关，不能作为基"}
            if B.det() == 0:
                return {"error": "基(Ⅱ) 的向量线性相关，不能作为基"}
            P = A.inv() * B  # 过渡矩阵：(β₁…βₙ) = (α₁…αₙ) P
            n = A.cols
            steps = [
                f"1. 基(Ⅰ) = (α₁, …, α{n})，基(Ⅱ) = (β₁, …, β{n})。",
                "2. 过渡矩阵 P 满足 (β₁…βₙ) = (α₁…αₙ) P。",
                "3. 故 P = A⁻¹B（其中 A、B 分别为两组基组成的矩阵）。",
                "4. 坐标变换：若向量在基(Ⅰ)下坐标为 x，在基(Ⅱ)下坐标为 y，则 x = Py，y = P⁻¹x。",
            ]
            return {
                "operation": "基变换与坐标变换",
                "matrix": matrix_to_list(P),
                "transform_matrix": matrix_to_list(P),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"基变换失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ③ 线性变换
    # ----------------------------------------------------------------
    def linear_transform(self, matrix_text: str) -> Dict:
        try:
            A = parse_matrix(matrix_text)
            colspace = A.columnspace()
            nullspace = A.nullspace()
            n = A.cols
            steps = [
                f"1. 线性变换 T 在给定基下的矩阵为 A（{A.rows}×{A.cols}）。",
                "2. 像空间 Im(T) = 列空间，其一组基为：",
            ]
            if colspace:
                for v in colspace:
                    steps.append(f"   ({', '.join(fmt(v[i]) for i in range(v.rows))})ᵀ")
            else:
                steps.append("   （零空间，即 {0}）")
            steps.append(f"   dim(Im T) = {len(colspace)}。")
            steps.append("3. 核空间 Ker(T) = 零空间，其一组基为：")
            if nullspace:
                for v in nullspace:
                    steps.append(f"   ({', '.join(fmt(v[i]) for i in range(v.rows))})ᵀ")
            else:
                steps.append("   （零空间，即 {0}）")
            steps.append(f"   dim(Ker T) = {len(nullspace)}。")
            steps.append(f"4. 维数定理：dim(Im T) + dim(Ker T) = {len(colspace)} + {len(nullspace)} = {len(colspace) + len(nullspace)} = n = {n}。")
            return {
                "operation": f"线性变换（{A.rows}×{A.cols}）",
                "matrix": matrix_to_list(A),
                "dim_image": len(colspace),
                "dim_kernel": len(nullspace),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"线性变换计算失败: {str(e)}"}
