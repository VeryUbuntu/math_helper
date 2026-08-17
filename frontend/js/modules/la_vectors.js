/**
 * 矩阵与线性代数 — 模块三：向量组计算
 * 对应后端 API: /api/la/linear_combination、linear_dependence、vector_rank、vector_space
 */

MathModules.register({
  category: 'linear_algebra',
  name: 'linear_combination',
  label: '线性组合',
  icon: '🧩',
  color: '#805ad5',
  apiEndpoint: '/api/la/linear_combination',
  calcBtnText: '判定线性表出',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'vectors', label: '向量组 α₁…αₙ', type: 'matrix', defaultValue: '1 0 0\n0 1 0\n0 0 1', placeholder: '每行一个向量' },
    { id: 'target', label: '目标向量 β', type: 'vector', defaultValue: '2, 3, 4', placeholder: '逗号或空格分隔' }
  ],
  quickResultsFields: [
    { label: '判定：', resolve: (d) => d.result || '-', colorStyle: '#e53e3e' },
    { label: '组合系数：', resolve: (d) => d.coeffs ? d.coeffs.join(', ') : '-' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 向量组的线性组合</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>定义</h4>
        <p class="text-muted">若存在数 $c_1, c_2, \\dots, c_n$ 使 $\\beta = c_1\\alpha_1 + c_2\\alpha_2 + \\dots + c_n\\alpha_n$，则称 $\\beta$ 可由 $\\alpha_1,\\dots,\\alpha_n$ <b>线性表出</b>。</p>
        <p class="text-muted">等价于线性方程组 $A c = \\beta$ 有解。</p>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'linear_dependence',
  label: '线性相关性',
  icon: '🔗',
  color: '#805ad5',
  apiEndpoint: '/api/la/linear_dependence',
  calcBtnText: '判定相关/无关',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'vectors', label: '向量组 α₁…αₙ', type: 'matrix', defaultValue: '1 2\n2 4', placeholder: '每行一个向量' }
  ],
  quickResultsFields: [
    { label: '判定：', resolve: (d) => d.result || '-', colorStyle: '#e53e3e' },
    { label: '秩：', resolve: (d) => d.rank ?? '-' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 向量组的线性相关性</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>判定</h4>
        <p class="text-muted">向量组线性相关 $\\Leftrightarrow$ 其组成的矩阵 $r(A) < n$（向量个数）。</p>
        <div class="math-block">$r(A) = n \\Rightarrow$ 线性无关；$r(A) < n \\Rightarrow$ 线性相关</div>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'vector_rank',
  label: '向量组的秩',
  icon: '📏',
  color: '#805ad5',
  apiEndpoint: '/api/la/vector_rank',
  calcBtnText: '求向量组秩',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'vectors', label: '向量组 α₁…αₙ', type: 'matrix', defaultValue: '1 0 0\n0 1 0\n1 1 0', placeholder: '每行一个向量' }
  ],
  quickResultsFields: [
    { label: '秩 = ', resolve: (d) => d.rank ?? '-', colorStyle: '#e53e3e' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 向量组的秩</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>定义</h4>
        <p class="text-muted">向量组的秩 = 极大线性无关组所含向量的个数 = 组成矩阵的秩。</p>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'vector_space',
  label: '向量空间',
  icon: '🌐',
  color: '#805ad5',
  apiEndpoint: '/api/la/vector_space',
  calcBtnText: '求基与维数',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'vectors', label: '向量组 α₁…αₙ', type: 'matrix', defaultValue: '1 0 0\n0 1 0\n1 1 0', placeholder: '每行一个向量' }
  ],
  quickResultsFields: [
    { label: '维数 dim = ', resolve: (d) => d.dim ?? '-', colorStyle: '#e53e3e' },
    { label: '基：', resolve: (d) => d.basis ? d.basis.join(', ') : '-' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 向量空间</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>基与维数</h4>
        <p class="text-muted">向量组张成的集合 $W = \\text{span}(\\alpha_1,\\dots,\\alpha_n)$ 对加法和数乘封闭，构成向量空间。</p>
        <p class="text-muted">$\\dim(W) = r(A)$，极大无关组即为一组基。</p>
      </div>
    </div>
  `
});
