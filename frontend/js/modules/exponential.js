/**
 * 指数函数模块 — MathModules 注册
 */
MathModules.register({
  name: 'exponential',
  label: '指数函数',
  icon: '📈',
  color: '#E53E3E',
  apiEndpoint: '/api/exponential',
  calcBtnText: '绘制指数图像',
  calcBtnColor: '#E53E3E',

  inputs: [
    { id: 'a', label: '底数 a =', defaultValue: '2', placeholder: '底数 (a>0, a≠1)' },
    { id: 'b', label: '系数 b =', defaultValue: '1', placeholder: '系数 (b>0)' }
  ],

  quickResultsFields: [
    {
      label: '函数解析式：',
      resolve: (data) => data.equation || '等待计算...',
      colorStyle: '#E53E3E'
    },
    {
      label: '单调性：',
      resolve: (data) => data.monotonicity || '-'
    },
    {
      label: '值域：',
      resolve: (data) => data.value_range || '-'
    }
  ],

  studyContent: `
    <div class="study-title" style="color:#E53E3E;">📖 指数函数深度研讨与中考进阶</div>
    <div class="study-grid">

      <div class="study-card">
        <h4>一、指数函数的基本形式</h4>
        <p class="text-muted">一般形式：</p>
        <div class="math-block" style="text-align: center; font-size: 1.1em;">
          $$y = a^x \\quad (a > 0, a \\neq 1)$$
        </div>
        <p class="text-muted">更一般的形式为 $y = b \\cdot a^x$，其中 $b$ 为系数。</p>
      </div>

      <div class="study-card">
        <h4>二、指数函数的图像特征</h4>
        <div class="math-block" style="font-size:0.95em;">
          <b>底数 $a > 1$</b>：图像从左向右上升，单调递增。<br>
          <b>底数 $0 < a < 1$</b>：图像从左向右下降，单调递减。<br><br>
          所有指数函数图像都恒过定点 $(0, 1)$。<br>
          $x$ 轴（$y=0$）是水平渐近线。
        </div>
      </div>

      <div class="study-card">
        <h4>三、指数运算法则</h4>
        <div class="math-block" style="font-size:0.9em;">
          $a^m \\cdot a^n = a^{m+n}$<br>
          $\\frac{a^m}{a^n} = a^{m-n}$<br>
          $(a^m)^n = a^{mn}$<br>
          $(ab)^n = a^n b^n$<br>
          $a^0 = 1$（$a \\neq 0$）<br>
          $a^{-n} = \\frac{1}{a^n}$
        </div>
      </div>

      <div class="study-card">
        <h4>四、指数函数与对数函数</h4>
        <p class="text-muted">指数函数 $y = a^x$ 与对数函数 $y = \\log_a x$ 互为反函数：</p>
        <div class="math-block" style="font-size:0.95em;">
          $a^{\\log_a x} = x$（$x > 0$）<br>
          $\\log_a (a^x) = x$<br><br>
          图像关于直线 $y = x$ 对称。
        </div>
      </div>

      <div class="study-card full-width">
        <h4>五、中考/高考常见题型与解题技巧</h4>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li><b>题型一：比较大小</b> — 化为同底数后比较指数，或利用中间量（如 0、1）进行比较。</li>
          <li><b>题型二：指数方程与不等式</b> — 利用指数函数的单调性，注意底数对不等号方向的影响。</li>
          <li><b>题型三：复合函数问题</b> — 令 $t = a^x$，化指数型复合函数为二次函数或其他基本函数。</li>
          <li><b>题型四：实际应用</b> — 指数增长模型（如人口增长、复利计算）与指数衰减模型（如放射性衰变）。</li>
        </ul>
      </div>

    </div>
  `
});