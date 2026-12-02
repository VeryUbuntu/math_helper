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
    <div class="study-title math-color">📖 整式乘除与因式分解 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、必须熟练的乘法公式</h4>
        <p class="text-muted">乘法公式是整式乘除与因式分解的<b>核心工具</b>，要做到能“正用、逆用、变形用”。</p>
        <div class="math-block">
          平方差：$(a+b)(a-b) = a^2 - b^2$<br>
          完全平方：$(a \\pm b)^2 = a^2 \\pm 2ab + b^2$<br>
          十字相乘法：$x^2 + (p+q)x + pq = (x+p)(x+q)$
        </div>
      </div>

      <div class="study-card">
        <h4>二、因式分解的“四步曲”</h4>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li><b>一提</b>：先提取各项的公因式。</li>
          <li><b>二套</b>：对照平方差、完全平方公式。</li>
          <li><b>三分组</b>：四项及以上可尝试分组分解。</li>
          <li><b>四检查</b>：分解到每个因式都不能再分为止。</li>
        </ul>
        <p class="text-muted"><i>易错提醒：</i>先提公因式再套公式，否则容易漏掉公因式或分解不彻底。</p>
      </div>

      <div class="study-card">
        <h4>三、十字相乘法（二次三项式）</h4>
        <p class="text-muted">对 $x^2 + bx + c$，找两个数 $p, q$，使 $p+q=b$、$pq=c$，则：</p>
        <div class="math-block">$$x^2 + bx + c = (x + p)(x + q)$$</div>
        <p class="text-muted">例：$x^2 - 5x + 6 = (x-2)(x-3)$，因为 $(-2)+(-3)=-5$，$(-2)\\times(-3)=6$。</p>
      </div>

      <div class="study-card full-width">
        <h4>四、高级思维扩展：杨辉三角与二项式展开</h4>
        <p class="text-muted">整式乘法的本质是<b>分配律的反复运用</b>。观察 $(a+b)^n$ 展开式的系数规律：</p>
        <div class="math-block" style="text-align:center;">
          $(a+b)^2 = a^2 + 2ab + b^2$<br>
          $(a+b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$
        </div>
        <p class="text-muted">系数恰好对应<b>杨辉三角</b>：每一行的数等于上一行相邻两数之和。这个规律在组合数学中对应“二项式系数” $C_n^k$，是代数与组合之间的第一座桥梁。</p>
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
    <div class="study-title math-color">📖 分式与分式方程 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、分式的基本性质</h4>
        <div class="math-block">$$\\frac{A}{B} = \\frac{A \\cdot M}{B \\cdot M} \\quad (M \\neq 0)$$</div>
        <p class="text-muted">分式的<b>约分</b>与<b>通分</b>都基于这一性质，约分要约到<b>最简分式</b>。</p>
      </div>

      <div class="study-card">
        <h4>二、分式的四则运算</h4>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li>加减：先通分，化为同分母再加减。</li>
          <li>乘除：分子乘分子、分母乘分母；除法转化为乘法（除式颠倒）。</li>
          <li>运算结果必须化为最简分式。</li>
        </ul>
      </div>

      <div class="study-card">
        <h4>三、解分式方程与验根</h4>
        <p class="text-muted">分式方程的关键一步是<b>验根</b>：</p>
        <div class="math-block">去分母 → 解整式方程 → 检验 → 舍去增根</div>
        <p class="text-muted"><b>增根产生原因：</b>去分母时两边同乘了可能为 0 的式子，因此使最简公分母为 0 的解必须舍去。</p>
      </div>

      <div class="study-card full-width">
        <h4>四、高级思维扩展：分式方程在工程与行程问题中的应用</h4>
        <p class="text-muted">分式方程是<b>应用题</b>的高频考点，核心是抓住“单位时间的工作量”或“速度”建立等量关系：</p>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size:0.95em; line-height:1.7;">
          🏗️ <b>工程问题：</b>工作量 = 工作效率 × 工作时间。设单独完成需要 $x$ 天，则效率为 $\\frac{1}{x}$。<br><br>
          🚗 <b>行程问题：</b>路程 = 速度 × 时间。多用于“顺流逆流”“相遇追及”等场景，注意设未知数后<b>检验解是否符合实际意义</b>。
        </div>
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
    <div class="study-title math-color">📖 二次根式 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、二次根式的性质</h4>
        <div class="math-block">
          $\\sqrt{ab} = \\sqrt{a}\\cdot\\sqrt{b} \\ (a\\ge0, b\\ge0)$<br>
          $\\sqrt{\\frac{a}{b}} = \\frac{\\sqrt{a}}{\\sqrt{b}} \\ (a\\ge0, b>0)$<br>
          $(\\sqrt{a})^2 = a \\ (a\\ge0)$
        </div>
      </div>

      <div class="study-card">
        <h4>二、最简二次根式</h4>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li>被开方数不含<b>能开得尽方的因数</b>。</li>
          <li>被开方数不含<b>分母</b>。</li>
          <li>分母中不含根号。</li>
        </ul>
      </div>

      <div class="study-card">
        <h4>三、二次根式的加减</h4>
        <p class="text-muted">先化简成<b>最简二次根式</b>，再合并<b>同类二次根式</b>（被开方数相同的根式）。</p>
        <div class="math-block">$\\sqrt{12} + \\sqrt{27} = 2\\sqrt{3} + 3\\sqrt{3} = 5\\sqrt{3}$</div>
      </div>

      <div class="study-card">
        <h4>四、分母有理化</h4>
        <p class="text-muted">分子分母同乘分母的<b>有理化因式</b>，使分母不含根号：</p>
        <div class="math-block">$$\\frac{1}{\\sqrt{2}} = \\frac{\\sqrt{2}}{2}, \\quad \\frac{1}{\\sqrt{a}+\\sqrt{b}} = \\frac{\\sqrt{a}-\\sqrt{b}}{a-b}$$</div>
      </div>

      <div class="study-card full-width">
        <h4>五、高级思维扩展：$\\sqrt{2}$ 的发现与第一次数学危机</h4>
        <p class="text-muted">古希腊毕达哥拉斯学派相信“万物皆数”（即一切量都可用整数或整数之比表示）。但当人们发现边长为 1 的正方形，其对角线长 $\\sqrt{2}$ <b>无法写成两个整数之比</b>时，直接动摇了整个学派的信仰，史称<b>第一次数学危机</b>。</p>
        <div class="math-block">$$\\sqrt{2} \\approx 1.4142135623\\ldots \\ \\text{是一个无限不循环小数（无理数）}$$</div>
        <p class="text-muted">这一发现把人类对“数”的认识从有理数拓展到实数，也说明了<b>严格证明</b>在数学中的重要性。</p>
      </div>
    </div>
  `
});
