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
    <div class="study-title math-color">📖 一元一次方程 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、等式的基本性质</h4>
        <div class="math-block">
          ① 等式两边同加（或同减）同一个数，等式仍成立。<br>
          ② 等式两边同乘（或同除）同一个<b>不为 0</b>的数，等式仍成立。
        </div>
      </div>

      <div class="study-card">
        <h4>二、解方程的五个步骤</h4>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li>去分母（两边同乘最简公分母）</li>
          <li>去括号</li>
          <li>移项（过等号变号）</li>
          <li>合并同类项</li>
          <li>系数化为 1</li>
        </ul>
      </div>

      <div class="study-card">
        <h4>三、形如 ax = b 的分类讨论</h4>
        <div class="math-block">
          $a \\neq 0$ 时，$x = \\frac{b}{a}$（唯一解）<br>
          $a = 0, b \\neq 0$ 时，方程无解<br>
          $a = 0, b = 0$ 时，方程有无穷多解
        </div>
      </div>

      <div class="study-card full-width">
        <h4>四、高级思维扩展：一元一次方程的应用建模</h4>
        <p class="text-muted">列方程解应用题的通用五步：<b>审、设、列、解、验答</b>。抓住题中的等量关系是关键。</p>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size:0.95em; line-height:1.7;">
          🏃 <b>追及问题：</b>快者路程 − 慢者路程 = 原相距路程。<br>
          🧮 <b>工程问题：</b>甲效率 + 乙效率 = 合作效率。
        </div>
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
    <div class="study-title math-color">📖 二元一次方程组 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、代入消元法</h4>
        <p class="text-muted">从一个方程中用一个未知数表示另一个未知数，代入另一方程，化为<b>一元一次方程</b>。</p>
        <div class="math-block">$\\begin{cases} x+y=5 \\\\ x-y=1 \\end{cases}$</div>
      </div>

      <div class="study-card">
        <h4>二、加减消元法</h4>
        <p class="text-muted">当两个方程中同一未知数的系数<b>相同或相反</b>时，把两方程相加或相减即可消元。</p>
      </div>

      <div class="study-card">
        <h4>三、解的情况与系数关系</h4>
        <div class="math-block">
          唯一解：对应系数不成比例<br>
          无解：系数成比例但常数项不成比例<br>
          无穷多解：系数与常数项都成比例
        </div>
      </div>

      <div class="study-card full-width">
        <h4>四、高级思维扩展：鸡兔同笼问题</h4>
        <p class="text-muted">“今有雉兔同笼，上有三十五头，下有九十四足，问雉兔各几何？”设鸡 $x$ 只、兔 $y$ 只：</p>
        <div class="math-block">$$\\begin{cases} x + y = 35 \\\\ 2x + 4y = 94 \\end{cases} \\implies x=23, y=12$$</div>
        <p class="text-muted">二元一次方程组是“把两个未知量同时设出来”的通用工具，比算术方法更直接、更易推广到多元情形。</p>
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
    <div class="study-title math-color">📖 一元一次不等式（组）· 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、不等式的基本性质</h4>
        <div class="math-block">
          ① 两边同加（减）同一个数，不等号方向不变。<br>
          ② 两边同乘（除）同一个<b>正数</b>，不等号方向不变。<br>
          ③ 两边同乘（除）同一个<b>负数</b>，不等号方向<b>改变</b>。
        </div>
      </div>

      <div class="study-card">
        <h4>二、解集的表示</h4>
        <p class="text-muted">解集可用<b>数轴</b>表示：大于向右画，小于向左画；空心圈表示不含端点，实心点表示含端点。</p>
      </div>

      <div class="study-card">
        <h4>三、不等式组的取解口诀</h4>
        <div class="math-block">同大取大；同小取小；<br>大小小大中间找；大大小小无处找（无解）。</div>
      </div>

      <div class="study-card full-width">
        <h4>四、高级思维扩展：不等式的方案设计问题</h4>
        <p class="text-muted">不等式（组）常用来解决“最省钱方案”“原料够不够用”等实际问题：</p>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size:0.95em; line-height:1.7;">
          🛒 <b>购买方案：</b>先根据题意列不等式组求出可选范围，再在整数解中比较费用。<br>
          📏 <b>约束条件：</b>“不超过”“至少”等关键词，分别对应 $\\le$ 与 $\\ge$。
        </div>
      </div>
    </div>
  `
});
