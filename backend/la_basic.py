"""
矩阵与线性代数 — 模块一：矩阵的基本运算
=========================================
包含：矩阵加法、矩阵数乘、矩阵乘法、求逆矩阵
"""
from typing import Dict
from backend.la_utils import parse_matrix, parse_scalar, fmt, matrix_to_list


class LinearAlgebraBasicModule:

    # ----------------------------------------------------------------
    # ① 矩阵加法 A + B
    # ----------------------------------------------------------------
    def matrix_add(self, A_text: str, B_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            B = parse_matrix(B_text)
            if A.shape != B.shape:
                return {"error": f"矩阵加法要求同型矩阵：A 为 {A.rows}×{A.cols}，B 为 {B.rows}×{B.cols}，无法相加"}
            C = A + B
            steps = [
                "1. 矩阵加法规则：只有同型矩阵（行数、列数都相等）才能相加。",
                f"2. 校验形状：A 与 B 均为 {A.rows}×{A.cols} 矩阵，满足条件。",
                "3. 对应元素相加：C[i,j] = A[i,j] + B[i,j]。",
            ]
            for i in range(A.rows):
                for j in range(A.cols):
                    steps.append(f"   C[{i+1},{j+1}] = {fmt(A[i,j])} + {fmt(B[i,j])} = {fmt(C[i,j])}")
            steps.append("4. 得到结果矩阵 C。")
            return {"operation": f"矩阵加法 A + B（{A.rows}×{A.cols}）", "matrix": matrix_to_list(C), "steps": steps}
        except Exception as e:
            return {"error": f"矩阵加法计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ② 矩阵数乘 k·A
    # ----------------------------------------------------------------
    def matrix_scalar_mul(self, A_text: str, k_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            k = parse_scalar(k_text)
            C = k * A
            steps = [
                "1. 数乘规则：数 k 与矩阵 A 相乘，等于用 k 乘以 A 的每一个元素。",
                f"2. 标量 k = {fmt(k)}，矩阵 A 为 {A.rows}×{A.cols}。",
                "3. 逐元素相乘：C[i,j] = k · A[i,j]。",
            ]
            for i in range(A.rows):
                for j in range(A.cols):
                    steps.append(f"   C[{i+1},{j+1}] = {fmt(k)} × {fmt(A[i,j])} = {fmt(C[i,j])}")
            steps.append("4. 得到结果矩阵 C。")
            return {"operation": f"矩阵数乘 k·A（k = {fmt(k)}）", "matrix": matrix_to_list(C), "steps": steps}
        except Exception as e:
            return {"error": f"矩阵数乘计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ③ 矩阵乘法 A × B
    # ----------------------------------------------------------------
    def matrix_mul(self, A_text: str, B_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            B = parse_matrix(B_text)
            if A.cols != B.rows:
                return {"error": f"矩阵乘法要求 A 的列数 = B 的行数：A 为 {A.rows}×{A.cols}，B 为 {B.rows}×{B.cols}，无法相乘"}
            C = A * B
            steps = [
                "1. 矩阵乘法规则：A(m×n) × B(n×p) = C(m×p)，要求 A 的列数等于 B 的行数。",
                f"2. 校验形状：A 为 {A.rows}×{A.cols}，B 为 {B.rows}×{B.cols}，满足条件，结果 C 为 {C.rows}×{C.cols}。",
                "3. 结果元素：C[i,j] = A 第 i 行与 B 第 j 列对应元素乘积之和。",
            ]
            if A.rows * B.cols <= 12:
                for i in range(A.rows):
                    for j in range(B.cols):
                        terms = " + ".join(f"({fmt(A[i,k])})×({fmt(B[k,j])})" for k in range(A.cols))
                        steps.append(f"   C[{i+1},{j+1}] = {terms} = {fmt(C[i,j])}")
            steps.append("4. 得到乘积矩阵 C。")
            return {"operation": f"矩阵乘法 A×B（结果 {C.rows}×{C.cols}）", "matrix": matrix_to_list(C), "steps": steps}
        except Exception as e:
            return {"error": f"矩阵乘法计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ④ 求逆矩阵 A⁻¹
    # ----------------------------------------------------------------
    def matrix_inverse(self, A_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            if A.rows != A.cols:
                return {"error": f"只有方阵才可能有逆矩阵：当前 A 为 {A.rows}×{A.cols}"}
            det = A.det()
            if det == 0:
                return {"error": f"该矩阵不可逆：行列式 det(A) = 0"}
            Ainv = A.inv()
            steps = [
                "1. 可逆性判定：方阵 A 可逆 ⇔ det(A) ≠ 0。",
                f"2. 计算行列式：det(A) = {fmt(det)} ≠ 0，故 A 可逆。",
                "3. 求逆矩阵：A⁻¹ = (1/det(A)) · adj(A)。",
                f"4. 得到逆矩阵 A⁻¹（{A.rows}×{A.cols}）。",
            ]
            return {"operation": f"求逆矩阵 A⁻¹（det = {fmt(det)}）", "matrix": matrix_to_list(Ainv), "steps": steps}
        except Exception as e:
            return {"error": f"求逆矩阵失败: {str(e)}"}
