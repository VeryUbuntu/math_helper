"""
矩阵与线性代数 — 模块四：相似矩阵与二次型
===========================================
包含：内积/长度/正交性、特征值与特征向量、相似对角化、
      配方法化二次型为标准形、正定二次型判定
"""
from typing import Dict
from sympy import Matrix, eye, sqrt
from backend.la_utils import parse_matrix, parse_vector, fmt, matrix_to_list


def _lagrange_reduce(A):
    """
    Lagrange 配方法：对实对称矩阵 A 实施合同变换，化为对角形。
    返回 (P, D)，满足 Pᵀ A P = D（D 为对角矩阵），即二次型 xᵀAx 经非退化替换 x = Py
    化为标准形 yᵀDy。
    """
    n = A.rows
    B = A.copy()
    P = eye(n)
    for k in range(n):
        # 若对角元为 0，找非零的 B[k][j]（j>k）做变量替换产生平方项。
        # 替换 x_j = t·y_k + y_j（其余变量不变）后，y_k² 的系数为 2t·a_kj + t²·a_jj；
        # t 取 1 或 -1 中使该系数非零者，可避免旧实现里系数仍为 0 导致的除零。
        if B[k, k] == 0:
            found = False
            for j in range(k + 1, n):
                a_kj = B[k, j]
                if a_kj != 0:
                    a_jj = B[j, j]
                    t = 1 if (2 * a_kj + a_jj) != 0 else -1
                    T = eye(n)
                    T[j, k] = t
                    B = T.T * B * T
                    P = P * T
                    found = True
                    break
            if not found:
                # 该行/列已全零，无需处理，继续下一个主元
                continue
            if B[k, k] == 0:
                # 理论上前面的 t 选择已保证非零，这里仅作防御
                continue
        # 消去第 k 行/列除 (k,k) 外的元素
        for j in range(k + 1, n):
            if B[k, j] != 0:
                c = B[k, j] / B[k, k]
                T = eye(n)
                T[k, j] = -c
                B = T.T * B * T
                P = P * T
    return P, B


class LinearAlgebraQuadraticFormModule:

    # ----------------------------------------------------------------
    # ① 内积、长度与正交性
    # ----------------------------------------------------------------
    def inner_product(self, u_text: str, v_text: str) -> Dict:
        try:
            u = parse_vector(u_text)
            v = parse_vector(v_text)
            if u.rows != v.rows:
                return {"error": f"两个向量维数不一致：u 为 {u.rows} 维，v 为 {v.rows} 维"}
            dot = (u.T * v)[0]
            lu2 = (u.T * u)[0]
            lv2 = (v.T * v)[0]
            lu = sqrt(lu2)
            lv = sqrt(lv2)
            steps = [
                f"1. 内积：⟨u, v⟩ = u·v = {' + '.join(f'{fmt(u[i])}×{fmt(v[i])}' for i in range(u.rows))} = {fmt(dot)}。",
                f"2. 长度：‖u‖ = √(u·u) = {fmt(lu)}，‖v‖ = √(v·v) = {fmt(lv)}。",
            ]
            orthogonal = dot == 0
            if orthogonal:
                steps.append("3. 因为 ⟨u, v⟩ = 0，故 u 与 v 正交。")
                cos_str = "0（正交）"
            else:
                if lu != 0 and lv != 0:
                    cos_val = dot / (lu * lv)
                    steps.append(f"3. 夹角余弦：cosθ = ⟨u,v⟩ / (‖u‖‖v‖) = {fmt(dot)} / ({fmt(lu)}·{fmt(lv)}) = {fmt(cos_val)}。")
                    cos_str = fmt(cos_val)
                    steps.append("4. 因为 ⟨u, v⟩ ≠ 0，故 u 与 v 不正交。")
                else:
                    cos_str = "-"
                    steps.append("3. 存在零向量，夹角无意义。")
            return {
                "operation": "内积、长度与正交性",
                "inner_product": fmt(dot),
                "length_u": fmt(lu),
                "length_v": fmt(lv),
                "orthogonal": "是" if orthogonal else "否",
                "cos": cos_str,
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"内积计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ② 特征值与特征向量
    # ----------------------------------------------------------------
    def eigen(self, A_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            if A.rows != A.cols:
                return {"error": f"只有方阵才有特征值：当前 A 为 {A.rows}×{A.cols}"}
            n = A.rows
            charpoly = A.charpoly()
            eigenvals = A.eigenvals()
            eigenvects = A.eigenvects()
            steps = [
                f"1. 特征多项式：det(λE - A) = {fmt(charpoly.as_expr())}。",
                "2. 求解特征方程 det(λE - A) = 0 得到特征值。",
            ]
            eig_parts = []
            for val, mult in eigenvals.items():
                eig_parts.append(f"λ = {fmt(val)}（{mult} 重）")
            steps.append("3. 特征值：" + "，".join(eig_parts) + "。")
            steps.append("4. 对每个特征值，解齐次方程组 (λE - A)x = 0 得到特征向量。")
            for val, mult, vecs in eigenvects:
                for v in vecs:
                    steps.append(f"   λ = {fmt(val)} 对应的特征向量：({', '.join(fmt(v[i]) for i in range(v.rows))})ᵀ")
            return {
                "operation": f"特征值与特征向量（{n}×{n}）",
                "matrix": matrix_to_list(A),
                "charpoly": fmt(charpoly.as_expr()),
                "eigenvalues": ", ".join(eig_parts),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"特征值计算失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ③ 相似矩阵 / 相似对角化
    # ----------------------------------------------------------------
    def similarity(self, A_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            if A.rows != A.cols:
                return {"error": f"只有方阵才可讨论对角化：当前 A 为 {A.rows}×{A.cols}"}
            n = A.rows
            diagable = A.is_diagonalizable()
            steps = [
                f"1. 矩阵 A 为 {n}×{n} 方阵。",
                "2. 判定可对角化：A 可对角化 ⇔ A 有 n 个线性无关的特征向量。",
            ]
            if diagable:
                P, D = A.diagonalize()
                steps.append("3. A 可对角化，存在可逆矩阵 P 使 P⁻¹AP = Λ（对角矩阵）。")
                steps.append(f"4. 对角矩阵 Λ 的对角元（特征值）：{', '.join(fmt(D[i,i]) for i in range(n))}。")
                return {
                    "operation": "相似对角化（可对角化）",
                    "matrix": matrix_to_list(D),
                    "diagonalizable": True,
                    "transform_matrix": matrix_to_list(P),
                    "steps": steps,
                }
            else:
                steps.append("3. A 不可对角化（特征向量个数不足 n 个）。")
                return {"operation": "相似对角化（不可对角化）", "matrix": matrix_to_list(A), "diagonalizable": False, "steps": steps}
        except Exception as e:
            return {"error": f"相似对角化失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ④ 配方法化二次型为标准形
    # ----------------------------------------------------------------
    def quadratic_form_standardize(self, A_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            if A.rows != A.cols:
                return {"error": f"二次型矩阵必须为方阵：当前为 {A.rows}×{A.cols}"}
            n = A.rows
            A = (A + A.T) / 2  # 对称化
            P, D = _lagrange_reduce(A)
            diag = [D[i, i] for i in range(n)]
            positive = sum(1 for d in diag if d > 0)
            negative = sum(1 for d in diag if d < 0)
            steps = [
                f"1. 二次型 f(x) = xᵀAx，其中 A 为 {n}×{n} 对称矩阵。",
                "2. 用 Lagrange 配方法逐步配方，实施合同变换 x = Py。",
                "3. 化得对角矩阵 D = PᵀAP。",
            ]
            terms = []
            for i, d in enumerate(diag):
                if d != 0:
                    coef = fmt(d)
                    var = f"y{i+1}"
                    if coef == "1":
                        terms.append(f"{var}²")
                    elif coef == "-1":
                        terms.append(f"-{var}²")
                    else:
                        terms.append(f"{coef}{var}²")
            standard_form = " + ".join(terms).replace("+ -", "- ")
            if not standard_form:
                standard_form = "0"
            steps.append(f"4. 标准形：f = {standard_form}。")
            steps.append(f"5. 惯性指数：正惯性指数 = {positive}，负惯性指数 = {negative}。")
            steps.append("6. 非退化线性替换 x = Py，其中：")
            for i in range(n):
                terms_i = " + ".join(f"({fmt(P[i, j])})y{j+1}" for j in range(n))
                steps.append(f"   x{i+1} = {terms_i}")
            return {
                "operation": "配方法化二次型为标准形",
                "matrix": matrix_to_list(D),
                "standard_form": standard_form,
                "positive_index": positive,
                "negative_index": negative,
                "transform_matrix": matrix_to_list(P),
                "steps": steps,
            }
        except Exception as e:
            return {"error": f"配方法失败: {str(e)}"}

    # ----------------------------------------------------------------
    # ⑤ 正定二次型判定
    # ----------------------------------------------------------------
    def positive_definite(self, A_text: str) -> Dict:
        try:
            A = parse_matrix(A_text)
            if A.rows != A.cols:
                return {"error": f"二次型矩阵必须为方阵：当前为 {A.rows}×{A.cols}"}
            n = A.rows
            A = (A + A.T) / 2
            steps = [
                f"1. 二次型矩阵 A 为 {n}×{n} 对称矩阵。",
                "2. 正定性判定：顺序主子式全部大于 0。",
            ]
            all_positive = True
            for k in range(1, n + 1):
                d = A[:k, :k].det()
                steps.append(f"   第 {k} 阶顺序主子式 Δ{k} = det(A_{k}) = {fmt(d)} {'> 0' if d > 0 else '≤ 0'}。")
                if d <= 0:
                    all_positive = False
            if all_positive:
                steps.append("3. 所有顺序主子式均大于 0，故二次型正定。")
                result = "正定"
            else:
                steps.append("3. 存在顺序主子式不大于 0，故二次型非正定。")
                result = "非正定"
            return {"operation": f"正定二次型判定（{result}）", "matrix": matrix_to_list(A), "result": result, "steps": steps}
        except Exception as e:
            return {"error": f"正定性判定失败: {str(e)}"}
