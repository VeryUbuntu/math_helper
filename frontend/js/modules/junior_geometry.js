/**
 * 初中函数与几何 — 一次函数、平面直角坐标系、锐角三角函数、圆的计算
 * 对应后端: linear_function.py / coordinate.py / right_triangle.py / circle_calc.py
 */

MathModules.register({
  name: 'linear_function',
  label: '一次函数',
  icon: '📈',
  color: '#3182ce',
  apiEndpoint: '/api/linear_function',
  calcBtnText: '绘制图像',
  inputs: [
    { id: 'k', label: '斜率 k =', defaultValue: '2', placeholder: '斜率' },
    { id: 'b', label: '截距 b =', defaultValue: '3', placeholder: '与 y 轴交点纵坐标' }
  ],
  quickResultsFields: [
    { label: '解析式：', resolve: (d) => d.equation || '-' },
    { label: '单调性：', resolve: (d) => d.monotonicity || '-' },
    { label: '与 y 轴交点：', resolve: (d) => d.y_intercept || '-' },
    { label: '与 x 轴交点：', resolve: (d) => d.x_intercept || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 一次函数 y = kx + b</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>k 与 b 的意义</h4>
        <p class="text-muted">k &gt; 0 上升、k &lt; 0 下降；b 是图像与 y 轴交点的纵坐标。</p>
      </div>
      <div class="study-card">
        <h4>正比例函数</h4>
        <p class="text-muted">当 b = 0 时，y = kx 是正比例函数，图像过原点。</p>
      </div>
    </div>
  `
});

MathModules.register({
  name: 'coordinate',
  label: '平面直角坐标系',
  icon: '🧭',
  color: '#3182ce',
  apiEndpoint: '/api/coordinate',
  calcBtnText: '分析点坐标',
  inputs: [
    { id: 'x', label: '横坐标 x =', defaultValue: '-2', placeholder: 'x' },
    { id: 'y', label: '纵坐标 y =', defaultValue: '3', placeholder: 'y' }
  ],
  quickResultsFields: [
    { label: '位置：', resolve: (d) => d.quadrant || '-' },
    { label: '关于 x 轴对称：', resolve: (d) => d.sym_x || '-' },
    { label: '关于 y 轴对称：', resolve: (d) => d.sym_y || '-' },
    { label: '关于原点对称：', resolve: (d) => d.sym_origin || '-' },
    { label: '到原点距离：', resolve: (d) => d.dist_origin || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 平面直角坐标系</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>对称规律</h4>
        <p class="text-muted">关于 x 轴对称：纵坐标变号；关于 y 轴对称：横坐标变号；关于原点对称：横纵都变号。</p>
      </div>
    </div>
  `
});

MathModules.register({
  name: 'right_triangle',
  label: '锐角三角函数',
  icon: '📐',
  color: '#3182ce',
  apiEndpoint: '/api/right_triangle',
  calcBtnText: '计算',
  inputs: [
    {
      id: 'mode', label: '功能 =', type: 'select', defaultValue: 'values',
      options: [
        { value: 'values', label: '已知角求三角函数值' },
        { value: 'solve', label: '解直角三角形' }
      ]
    },
    { id: 'angle', label: '锐角 θ（°）=', defaultValue: '30', placeholder: '角度' },
    { id: 'a', label: '直角边 a =', defaultValue: '3', placeholder: '对边' },
    { id: 'b', label: '直角边 b =', defaultValue: '4', placeholder: '邻边' }
  ],
  validateInput(inputEl) {
    if (inputEl.tagName === 'SELECT') return true;
    return undefined;
  },
  buildRequestBody(inputs) {
    return {
      mode: document.getElementById('input-right_triangle-mode').value.trim(),
      angle: MathModules.parseFraction(document.getElementById('input-right_triangle-angle').value),
      a: MathModules.parseFraction(document.getElementById('input-right_triangle-a').value),
      b: MathModules.parseFraction(document.getElementById('input-right_triangle-b').value)
    };
  },
  quickResultsFields: [
    { label: 'sinθ：', resolve: (d) => d.sin || '-' },
    { label: 'cosθ：', resolve: (d) => d.cos || '-' },
    { label: 'tanθ：', resolve: (d) => d.tan || '-' },
    { label: '斜边 c：', resolve: (d) => d.c || '-' },
    { label: '∠A：', resolve: (d) => d.angle_A ? d.angle_A + '°' : '-' },
    { label: '∠B：', resolve: (d) => d.angle_B ? d.angle_B + '°' : '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 锐角三角函数</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>定义</h4>
        <div class="math-block">
          $\\sin\\theta = \\frac{\\text{对边}}{\\text{斜边}}$<br>
          $\\cos\\theta = \\frac{\\text{邻边}}{\\text{斜边}}$<br>
          $\\tan\\theta = \\frac{\\text{对边}}{\\text{邻边}}$
        </div>
      </div>
      <div class="study-card">
        <h4>特殊角</h4>
        <p class="text-muted">30°、45°、60° 的三角函数值要熟记。</p>
      </div>
    </div>
  `
});

MathModules.register({
  name: 'circle_calc',
  label: '弧长与扇形',
  icon: '⭕',
  color: '#3182ce',
  apiEndpoint: '/api/circle_calc',
  calcBtnText: '计算',
  inputs: [
    { id: 'r', label: '半径 r =', defaultValue: '3', placeholder: '半径' },
    { id: 'n', label: '圆心角 n（°）=', defaultValue: '60', placeholder: '角度' },
    { id: 'l', label: '圆锥母线 L（可留空）=', defaultValue: '5', optional: true, placeholder: '留空则不算圆锥' }
  ],
  quickResultsFields: [
    { label: '弧长：', resolve: (d) => d.arc_length || '-' },
    { label: '扇形面积：', resolve: (d) => d.sector_area || '-' },
    { label: '圆锥侧面积：', resolve: (d) => d.lateral || '-' },
    { label: '圆锥全面积：', resolve: (d) => d.total || '-' }
  ],
  studyContent: `
    <div class="study-title math-color">📖 弧长、扇形与圆锥</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>公式</h4>
        <div class="math-block">
          弧长 $l = \\frac{n\\pi r}{180}$<br>
          扇形面积 $S = \\frac{n\\pi r^2}{360} = \\frac{1}{2}lr$
        </div>
      </div>
      <div class="study-card">
        <h4>圆锥</h4>
        <p class="text-muted">侧面积 $S = \\pi rL$，全面积 $S = \\pi r(L + r)$。</p>
      </div>
    </div>
  `
});
