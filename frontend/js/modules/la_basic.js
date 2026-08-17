/**
 * 矩阵与线性代数 — 模块一：矩阵的基本运算
 * 对应后端 API: /api/la/matrix_add、matrix_scalar_mul、matrix_mul、matrix_inverse
 */

MathModules.register({
  category: 'linear_algebra',
  name: 'matrix_add',
  label: '矩阵加法',
  icon: '➕',
  color: '#805ad5',
  apiEndpoint: '/api/la/matrix_add',
  calcBtnText: '计算 A + B',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'A', label: '矩阵 A', type: 'matrix', defaultValue: '1 2 3\n4 5 6', placeholder: '每行一个矩阵行，元素用空格或逗号分隔' },
    { id: 'B', label: '矩阵 B', type: 'matrix', defaultValue: '7 8 9\n1 2 3', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '运算：', resolve: (d) => d.operation || '-', colorStyle: '#805ad5' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 矩阵加法</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>定义与法则</h4>
        <p class="text-muted">只有<b>同型矩阵</b>（行数、列数均相等）才能相加。对应位置元素相加：$C_{ij} = A_{ij} + B_{ij}$。</p>
        <div class="math-block">$(A + B)_{ij} = A_{ij} + B_{ij}$<br>交换律：$A+B=B+A$；结合律：$(A+B)+C=A+(B+C)$</div>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'matrix_scalar_mul',
  label: '矩阵数乘',
  icon: '✖️',
  color: '#805ad5',
  apiEndpoint: '/api/la/matrix_scalar_mul',
  calcBtnText: '计算 k·A',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'k', label: '标量 k', defaultValue: '2', placeholder: '支持分数如 2/3' },
    { id: 'A', label: '矩阵 A', type: 'matrix', defaultValue: '1 2\n3 4', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '运算：', resolve: (d) => d.operation || '-', colorStyle: '#805ad5' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 矩阵数乘</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>定义</h4>
        <p class="text-muted">数 $k$ 与矩阵 $A$ 相乘，等于用 $k$ 乘以 $A$ 的每一个元素。</p>
        <div class="math-block">$(kA)_{ij} = k \\cdot A_{ij}$</div>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'matrix_mul',
  label: '矩阵乘法',
  icon: '✖️',
  color: '#805ad5',
  apiEndpoint: '/api/la/matrix_mul',
  calcBtnText: '计算 A × B',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'A', label: '矩阵 A (m×n)', type: 'matrix', defaultValue: '1 2 3\n4 5 6', placeholder: '每行一个矩阵行' },
    { id: 'B', label: '矩阵 B (n×p)', type: 'matrix', defaultValue: '7 8\n9 10\n11 12', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '运算：', resolve: (d) => d.operation || '-', colorStyle: '#805ad5' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 矩阵乘法</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>定义与条件</h4>
        <p class="text-muted">$A(m\\times n) \\times B(n\\times p) = C(m\\times p)$，要求 A 的<b>列数</b>等于 B 的<b>行数</b>。</p>
        <div class="math-block">$C_{ij} = \\sum_{k=1}^{n} A_{ik}B_{kj}$</div>
        <p class="text-muted">注意：矩阵乘法<b>不满足交换律</b>，即一般 $AB \\neq BA$。</p>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'matrix_inverse',
  label: '求逆矩阵',
  icon: '🔄',
  color: '#805ad5',
  apiEndpoint: '/api/la/matrix_inverse',
  calcBtnText: '求 A⁻¹',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'matrix', label: '矩阵 A（方阵）', type: 'matrix', defaultValue: '1 2\n3 4', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '运算：', resolve: (d) => d.operation || '-', colorStyle: '#805ad5' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 求逆矩阵</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>可逆条件</h4>
        <p class="text-muted">方阵 $A$ 可逆 $\\Leftrightarrow$ $\\det(A) \\neq 0$。逆矩阵满足 $AA^{-1} = A^{-1}A = E$。</p>
        <div class="math-block">$A^{-1} = \\frac{1}{\\det(A)} A^{*}$</div>
      </div>
    </div>
  `
});
