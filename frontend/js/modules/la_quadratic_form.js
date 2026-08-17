/**
 * 矩阵与线性代数 — 模块四：相似矩阵与二次型
 * 对应后端 API: /api/la/inner_product、eigen、similarity、quadratic_form_standardize、positive_definite
 */

MathModules.register({
  category: 'linear_algebra',
  name: 'inner_product',
  label: '内积与正交',
  icon: '📐',
  color: '#805ad5',
  apiEndpoint: '/api/la/inner_product',
  calcBtnText: '计算内积',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'u', label: '向量 u', type: 'vector', defaultValue: '1, 2, 3', placeholder: '逗号或空格分隔' },
    { id: 'v', label: '向量 v', type: 'vector', defaultValue: '4, 5, 6', placeholder: '逗号或空格分隔' }
  ],
  quickResultsFields: [
    { label: '内积 ⟨u,v⟩ = ', resolve: (d) => d.inner_product ?? '-', colorStyle: '#e53e3e' },
    { label: '‖u‖ = ', resolve: (d) => d.length_u ?? '-' },
    { label: '‖v‖ = ', resolve: (d) => d.length_v ?? '-' },
    { label: '正交：', resolve: (d) => d.orthogonal ?? '-' },
    { label: 'cosθ = ', resolve: (d) => d.cos ?? '-' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 内积、长度与正交性</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>基本概念</h4>
        <div class="math-block">
          内积：$\\langle u, v \\rangle = \\sum u_i v_i$<br>
          长度：$\\|u\\| = \\sqrt{\\langle u,u \\rangle}$<br>
          正交：$\\langle u,v \\rangle = 0$
        </div>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'eigen',
  label: '特征值与特征向量',
  icon: '🔢',
  color: '#805ad5',
  apiEndpoint: '/api/la/eigen',
  calcBtnText: '求特征值',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'matrix', label: '矩阵 A（方阵）', type: 'matrix', defaultValue: '2 1\n1 2', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '特征值：', resolve: (d) => d.eigenvalues || '-', colorStyle: '#e53e3e' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 特征值与特征向量</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>定义</h4>
        <p class="text-muted">若 $Ax = \\lambda x$（$x \\neq 0$），则 $\\lambda$ 为特征值，$x$ 为对应的特征向量。</p>
        <div class="math-block">特征方程：$\\det(\\lambda E - A) = 0$</div>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'similarity',
  label: '相似对角化',
  icon: '🔁',
  color: '#805ad5',
  apiEndpoint: '/api/la/similarity',
  calcBtnText: '判定对角化',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'matrix', label: '矩阵 A（方阵）', type: 'matrix', defaultValue: '2 1\n1 2', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '是否可对角化：', resolve: (d) => (d.diagonalizable ? '是' : '否'), colorStyle: '#e53e3e' },
    { html: true, resolve: (d) => d.transform_matrix ? '<p class="matrix-label">变换矩阵 P：</p>' + MathModules.formatMatrix(d.transform_matrix) : '' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 相似矩阵与对角化</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>可对角化条件</h4>
        <p class="text-muted">$n$ 阶方阵 $A$ 可对角化 $\\Leftrightarrow$ $A$ 有 $n$ 个线性无关的特征向量。</p>
        <div class="math-block">$P^{-1}AP = \\Lambda$（对角矩阵）</div>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'quadratic_form_standardize',
  label: '配方法化标准形',
  icon: '🧮',
  color: '#805ad5',
  apiEndpoint: '/api/la/quadratic_form_standardize',
  calcBtnText: '化标准形',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'matrix', label: '二次型矩阵 A（对称）', type: 'matrix', defaultValue: '2 1\n1 3', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '标准形：', resolve: (d) => d.standard_form || '-', colorStyle: '#e53e3e' },
    { label: '惯性指数：', resolve: (d) => d.positive_index != null ? `正 ${d.positive_index}，负 ${d.negative_index}` : '-' },
    { html: true, resolve: (d) => d.transform_matrix ? '<p class="matrix-label">线性替换 x = Py：</p>' + MathModules.formatMatrix(d.transform_matrix) : '' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 配方法化二次型为标准形</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>Lagrange 配方法</h4>
        <p class="text-muted">二次型 $f = x^T A x$（$A$ 对称），通过非退化线性替换 $x = Py$ 化为标准形（只含平方项）。</p>
        <div class="math-block">$f = d_1 y_1^2 + d_2 y_2^2 + \\dots + d_n y_n^2$</div>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'positive_definite',
  label: '正定二次型',
  icon: '✅',
  color: '#805ad5',
  apiEndpoint: '/api/la/positive_definite',
  calcBtnText: '判定正定性',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'matrix', label: '二次型矩阵 A（对称）', type: 'matrix', defaultValue: '2 1\n1 2', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '判定：', resolve: (d) => d.result || '-', colorStyle: '#e53e3e' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 正定二次型</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>判定定理</h4>
        <p class="text-muted">实对称矩阵 $A$ 正定 $\\Leftrightarrow$ 所有<b>顺序主子式</b>均大于 0。</p>
        <div class="math-block">$\\Delta_1 > 0,\\ \\Delta_2 > 0,\\ \\dots,\\ \\Delta_n > 0$</div>
      </div>
    </div>
  `
});
