/**
 * 矩阵与线性代数 — 模块二：初等变换、秩与线性方程组
 * 对应后端 API: /api/la/elementary_transform、matrix_rank、linear_system
 */

MathModules.register({
  category: 'linear_algebra',
  name: 'elementary_transform',
  label: '初等变换',
  icon: '📐',
  color: '#805ad5',
  apiEndpoint: '/api/la/elementary_transform',
  calcBtnText: '化行最简形',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'matrix', label: '矩阵 A', type: 'matrix', defaultValue: '1 2 3\n4 5 6\n7 8 9', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '运算：', resolve: (d) => d.operation || '-', colorStyle: '#805ad5' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 矩阵的初等变换</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>三种初等行变换</h4>
        <ul class="bullet-list">
          <li>交换两行：$r_i \\leftrightarrow r_j$</li>
          <li>某行乘以非零常数：$r_i \\times k$（$k \\neq 0$）</li>
          <li>某行的 k 倍加到另一行：$r_j + k r_i$</li>
        </ul>
        <p class="text-muted">行最简形：主元为 1 且主元所在列其余元素均为 0。</p>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'matrix_rank',
  label: '矩阵的秩',
  icon: '📏',
  color: '#805ad5',
  apiEndpoint: '/api/la/matrix_rank',
  calcBtnText: '求 r(A)',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'matrix', label: '矩阵 A', type: 'matrix', defaultValue: '1 2 3\n4 5 6\n7 8 9', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: '秩 r(A) = ', resolve: (d) => d.rank ?? '-', colorStyle: '#e53e3e' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 矩阵的秩</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>定义</h4>
        <p class="text-muted">矩阵的秩 = 化行阶梯形后<b>非零行的个数</b>，记为 $r(A)$。</p>
        <div class="math-block">$r(A) = $ 非零行数 $\\le \\min(m, n)$</div>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'linear_system',
  label: '线性方程组',
  icon: '⚖️',
  color: '#805ad5',
  apiEndpoint: '/api/la/linear_system',
  calcBtnText: '解 AX = b',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'A', label: '系数矩阵 A', type: 'matrix', defaultValue: '2 1\n1 -1', placeholder: '每行一个矩阵行' },
    { id: 'b', label: '常数列 b', type: 'vector', defaultValue: '5, 1', placeholder: '逗号或空格分隔，如 5, 1' }
  ],
  quickResultsFields: [
    { label: '解的类型：', resolve: (d) => d.solution_type || '-', colorStyle: '#e53e3e' },
    { label: '解：', resolve: (d) => d.solution_text || (d.solution ? d.solution.join(', ') : '-') }
  ],
  studyContent: `
    <div class="study-title la-color">📖 线性方程组求解</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>解的判定（秩判据）</h4>
        <ul class="bullet-list">
          <li>$r(A) < r(A|b)$：无解</li>
          <li>$r(A) = r(A|b) = n$：唯一解</li>
          <li>$r(A) = r(A|b) < n$：无穷多解</li>
        </ul>
      </div>
    </div>
  `
});
