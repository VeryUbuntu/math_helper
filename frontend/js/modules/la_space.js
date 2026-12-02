/**
 * 矩阵与线性代数 — 模块五：线性空间
 * 对应后端 API: /api/la/basis_coordinates、change_of_basis、linear_transform
 */

MathModules.register({
  category: 'linear_algebra',
  name: 'basis_coordinates',
  label: '基与坐标',
  icon: '🧭',
  color: '#805ad5',
  apiEndpoint: '/api/la/basis_coordinates',
  calcBtnText: '求基与坐标',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'vectors', label: '向量组 α₁…αₙ', type: 'matrix', defaultValue: '1 0\n0 1', placeholder: '每行一个向量' },
    { id: 'target', label: '目标向量 β（可选）', type: 'vector', defaultValue: '3, 4', optional: true, placeholder: '逗号或空格分隔，留空则只求基' }
  ],
  quickResultsFields: [
    { label: '维数 dim = ', resolve: (d) => d.dim ?? '-', colorStyle: '#e53e3e' },
    { label: '基：', resolve: (d) => d.basis ? d.basis.join(', ') : '-' },
    { label: '坐标：', resolve: (d) => d.coords ? '(' + d.coords.join(', ') + ')' : '-' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 维数、基与坐标</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>概念</h4>
        <p class="text-muted">向量组的极大无关组构成其张成空间的一组<b>基</b>，基所含向量个数即<b>维数</b>。</p>
        <p class="text-muted">向量在基下的<b>坐标</b> = 用基线性表出该向量的系数。</p>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'change_of_basis',
  label: '基变换',
  icon: '🔄',
  color: '#805ad5',
  apiEndpoint: '/api/la/change_of_basis',
  calcBtnText: '求过渡矩阵',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'basis1', label: '基(Ⅰ)', type: 'matrix', defaultValue: '1 0\n0 1', placeholder: '每行一个基向量' },
    { id: 'basis2', label: '基(Ⅱ)', type: 'matrix', defaultValue: '1 1\n1 -1', placeholder: '每行一个基向量' }
  ],
  quickResultsFields: [
    { label: '过渡矩阵 P（见左图）：', resolve: (d) => d.matrix ? d.matrix.length + '×' + d.matrix[0].length : '-' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 基变换与坐标变换</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>过渡矩阵</h4>
        <p class="text-muted">设基(Ⅰ) = $(\\alpha_1,\\dots,\\alpha_n)$，基(Ⅱ) = $(\\beta_1,\\dots,\\beta_n)$，过渡矩阵 $P$ 满足：</p>
        <div class="math-block">$(\\beta_1,\\dots,\\beta_n) = (\\alpha_1,\\dots,\\alpha_n) P$</div>
        <p class="text-muted">坐标变换：$x = Py$，$y = P^{-1}x$。</p>
      </div>
    </div>
  `
});

MathModules.register({
  category: 'linear_algebra',
  name: 'linear_transform',
  label: '线性变换',
  icon: '🛠️',
  color: '#805ad5',
  apiEndpoint: '/api/la/linear_transform',
  calcBtnText: '求像与核',
  calcBtnColor: '#805ad5',
  inputsAsStrings: true,
  inputs: [
    { id: 'matrix', label: '变换矩阵 A', type: 'matrix', defaultValue: '1 2\n3 6', placeholder: '每行一个矩阵行' }
  ],
  quickResultsFields: [
    { label: 'dim(Im T) = ', resolve: (d) => d.dim_image ?? '-', colorStyle: '#e53e3e' },
    { label: 'dim(Ker T) = ', resolve: (d) => d.dim_kernel ?? '-' }
  ],
  studyContent: `
    <div class="study-title la-color">📖 线性变换</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>像空间与核空间</h4>
        <p class="text-muted">像空间 $\\text{Im}(T)$ = 矩阵的<b>列空间</b>；核空间 $\\text{Ker}(T)$ = 矩阵的<b>零空间</b>。</p>
        <div class="math-block">维数定理：$\\dim(\\text{Im}T) + \\dim(\\text{Ker}T) = n$</div>
      </div>
    </div>
  `
});
