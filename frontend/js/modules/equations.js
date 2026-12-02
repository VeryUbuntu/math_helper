/**
 * 初中代数（二）— 方程与不等式
 * 对应后端: backend/equations.py
 */

MathModules.register({
  name: 'linear_equation',
  label: '一元一次方程',
  icon: '⚖️',
  color: '#2b6cb0',
  apiEndpoint: '/api/linear_equation',
  calcBtnText: '解方程',
  inputsAsStrings: true,
  inputs: [
    { id: 'equation', label: '方程 =', defaultValue: '2x + 3 = 7', placeholder: '如 2x + 3 = 7 或 3(x-1) = 2x + 1' }
  ],
  validateInput(inputEl) {
    return inputEl.value.trim() ? true : '请输入方程';
  },
  quickResultsFields: [
    { label: '解：', resolve: (d) => d.result_text || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 一元一次方程</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>求解步骤</h4>
        <ul class="bullet-list">
          <li>去分母、去括号</li>
          <li>移项（过等号变号）</li>
          <li>合并同类项</li>
          <li>系数化为 1</li>
        </ul>
      </div>
    </div>
  `
});

MathModules.register({
  name: 'linear_system2',
  label: '二元一次方程组',
  icon: '🔗',
  color: '#2b6cb0',
  apiEndpoint: '/api/linear_system2',
  calcBtnText: '解方程组',
  inputsAsStrings: true,
  inputs: [
    { id: 'eq1', label: '方程① =', defaultValue: 'x + y = 5', placeholder: '如 x + y = 5' },
    { id: 'eq2', label: '方程② =', defaultValue: 'x - y = 1', placeholder: '如 x - y = 1' }
  ],
  validateInput(inputEl) {
    return inputEl.value.trim() ? true : '请输入方程';
  },
  quickResultsFields: [
    { label: '解：', resolve: (d) => d.result_text || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 二元一次方程组</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>代入消元法</h4>
        <p class="text-muted">把一个未知数用另一个表示，代入另一方程求解。</p>
      </div>
      <div class="study-card">
        <h4>加减消元法</h4>
        <p class="text-muted">把两个方程相加或相减，先消去一个未知数。</p>
      </div>
    </div>
  `
});

MathModules.register({
  name: 'linear_inequality',
  label: '一元一次不等式（组）',
  icon: '📉',
  color: '#2b6cb0',
  apiEndpoint: '/api/linear_inequality',
  calcBtnText: '解不等式',
  inputsAsStrings: true,
  inputs: [
    { id: 'ineq1', label: '不等式① =', defaultValue: '2x - 3 > 1', placeholder: '如 2x - 3 > 1' },
    { id: 'ineq2', label: '不等式②（可留空）=', defaultValue: '', optional: true, placeholder: '留空则解单个不等式' }
  ],
  validateInput(inputEl) {
    // 不等式②可留空；其余非空即可（格式交给后端解析）
    if (inputEl.id === 'input-linear_inequality-ineq2') return true;
    return inputEl.value.trim() ? true : '请输入不等式';
  },
  quickResultsFields: [
    { label: '解集：', resolve: (d) => d.result_text || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 一元一次不等式（组）</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>注意</h4>
        <p class="text-muted">两边同乘或同除一个<b>负数</b>时，不等号方向要<b>改变</b>。</p>
      </div>
      <div class="study-card">
        <h4>不等式组</h4>
        <p class="text-muted">先分别解每个不等式，再取解集的<b>公共部分</b>（交集）。</p>
      </div>
    </div>
  `
});
