/**
 * 初中代数（一）— 整式、分式、二次根式
 * 对应后端: backend/algebra_expressions.py
 */

MathModules.register({
  name: 'polynomial',
  label: '整式与因式分解',
  icon: '🧩',
  color: '#2b6cb0',
  apiEndpoint: '/api/polynomial',
  calcBtnText: '开始计算',
  inputsAsStrings: true,
  inputs: [
    { id: 'expr', label: '整式 =', defaultValue: 'x^2 - 4', placeholder: '如 (x+2)(x-2) 或 x^2 - 4' },
    {
      id: 'mode', label: '操作 =', type: 'select', defaultValue: 'factor',
      options: [
        { value: 'factor', label: '因式分解' },
        { value: 'expand', label: '整式乘法展开' }
      ]
    }
  ],
  validateInput(inputEl) {
    if (inputEl.tagName === 'SELECT') return true;
    return inputEl.value.trim() ? true : '请输入整式';
  },
  quickResultsFields: [
    { label: '结果：', resolve: (d) => d.result_text || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 整式乘除与因式分解</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>乘法公式</h4>
        <div class="math-block">
          平方差：$(a+b)(a-b) = a^2 - b^2$<br>
          完全平方：$(a \\pm b)^2 = a^2 \\pm 2ab + b^2$
        </div>
      </div>
      <div class="study-card">
        <h4>因式分解步骤</h4>
        <ul class="bullet-list">
          <li>一提：提取公因式</li>
          <li>二套：套乘法公式</li>
          <li>三分组：分组分解</li>
          <li>四检查：分解到不能再分为止</li>
        </ul>
      </div>
    </div>
  `
});

MathModules.register({
  name: 'rational',
  label: '分式与分式方程',
  icon: '➗',
  color: '#2b6cb0',
  apiEndpoint: '/api/rational',
  calcBtnText: '开始计算',
  inputsAsStrings: true,
  inputs: [
    { id: 'expr', label: '分式 / 方程 =', defaultValue: '(x^2 - 1)/(x - 1)', placeholder: '如 1/x = 2/(x+1)' },
    {
      id: 'mode', label: '操作 =', type: 'select', defaultValue: 'simplify',
      options: [
        { value: 'simplify', label: '分式化简' },
        { value: 'solve', label: '解分式方程' }
      ]
    }
  ],
  validateInput(inputEl) {
    if (inputEl.tagName === 'SELECT') return true;
    return inputEl.value.trim() ? true : '请输入分式或方程';
  },
  quickResultsFields: [
    { label: '结果：', resolve: (d) => d.result_text || '-' },
    { label: '增根：', resolve: (d) => (d.extraneous && d.extraneous.length) ? d.extraneous.join(', ') : '无' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 分式与分式方程</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>化简</h4>
        <p class="text-muted">分子分母因式分解后约去公因式，注意分母不能为 0。</p>
      </div>
      <div class="study-card">
        <h4>解分式方程</h4>
        <p class="text-muted">去分母 → 解整式方程 → <b>验根</b>（使分母为 0 的解是增根，必须舍去）。</p>
      </div>
    </div>
  `
});

MathModules.register({
  name: 'radical',
  label: '二次根式',
  icon: '√',
  color: '#2b6cb0',
  apiEndpoint: '/api/radical',
  calcBtnText: '开始计算',
  inputsAsStrings: true,
  inputs: [
    { id: 'expr', label: '根式 =', defaultValue: 'sqrt(12) + sqrt(27)', placeholder: '如 sqrt(12) 或 1/sqrt(2)' },
    {
      id: 'mode', label: '操作 =', type: 'select', defaultValue: 'simplify',
      options: [
        { value: 'simplify', label: '化简' },
        { value: 'rationalize', label: '分母有理化' }
      ]
    }
  ],
  validateInput(inputEl) {
    if (inputEl.tagName === 'SELECT') return true;
    return inputEl.value.trim() ? true : '请输入根式';
  },
  quickResultsFields: [
    { label: '结果：', resolve: (d) => d.result_text || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 二次根式</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>化简</h4>
        <p class="text-muted">$\\sqrt{12} = \\sqrt{4 \\times 3} = 2\\sqrt{3}$，把平方因数开方提出。</p>
      </div>
      <div class="study-card">
        <h4>分母有理化</h4>
        <p class="text-muted">$\\frac{1}{\\sqrt{2}} = \\frac{\\sqrt{2}}{2}$，分子分母同乘分母的有理化因式。</p>
      </div>
    </div>
  `
});
