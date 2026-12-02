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
    <div class="study-title math-color">📖 一次函数 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、图像与性质</h4>
        <p class="text-muted">一次函数 $y = kx + b$ 的图像是一条直线。</p>
        <div class="math-block">
          $k \\gt 0$：从左到右上升（增函数）<br>
          $k \\lt 0$：从左到右下降（减函数）<br>
          $b$：图像与 $y$ 轴交点的纵坐标
        </div>
      </div>

      <div class="study-card">
        <h4>二、正比例函数</h4>
        <p class="text-muted">当 $b = 0$ 时，$y = kx$ 是正比例函数，图像是<b>过原点</b>的直线。</p>
      </div>

      <div class="study-card">
        <h4>三、待定系数法</h4>
        <p class="text-muted">已知两点（或一点与斜率）求解析式：设 $y = kx + b$，代入已知条件列方程组求 $k, b$。</p>
      </div>

      <div class="study-card">
        <h4>四、一次函数与方程、不等式</h4>
        <p class="text-muted">$kx + b = 0$ 的解是直线与 $x$ 轴交点的横坐标；$kx + b \\gt 0$ 的解集是直线在 $x$ 轴上方部分对应的 $x$ 范围。</p>
      </div>

      <div class="study-card full-width">
        <h4>五、高级思维扩展：一次函数的现实建模</h4>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size:0.95em; line-height:1.7;">
          🚕 <b>出租车计价：</b>总费用 = 起步价 + 超出里程 × 单价，是典型的分段一次函数。<br>
          🏃 <b>匀速直线运动：</b>$s = vt$，路程随时间均匀变化，正是一次函数。
        </div>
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
    <div class="study-title math-color">📖 平面直角坐标系 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、坐标与象限</h4>
        <div class="math-block">
          第一象限 $(+, +)$；第二象限 $(-, +)$<br>
          第三象限 $(-, -)$；第四象限 $(+, -)$
        </div>
        <p class="text-muted">坐标轴上的点不属于任何象限。</p>
      </div>

      <div class="study-card">
        <h4>二、点的对称规律</h4>
        <div class="math-block">
          关于 $x$ 轴：$(x, y) \\to (x, -y)$<br>
          关于 $y$ 轴：$(x, y) \\to (-x, y)$<br>
          关于原点：$(x, y) \\to (-x, -y)$
        </div>
      </div>

      <div class="study-card">
        <h4>三、点到坐标轴与原点距离</h4>
        <div class="math-block">
          到 $x$ 轴距离 $= |y|$；到 $y$ 轴距离 $= |x|$<br>
          到原点距离 $= \\sqrt{x^2 + y^2}$
        </div>
      </div>

      <div class="study-card">
        <h4>四、点的平移</h4>
        <p class="text-muted">左右平移改变横坐标：<b>左减右加</b>；上下平移改变纵坐标：<b>下减上加</b>。</p>
      </div>

      <div class="study-card full-width">
        <h4>五、高级思维扩展：笛卡尔与解析几何的诞生</h4>
        <p class="text-muted">传说笛卡尔看到墙角蜘蛛网上的位置，萌生了“用一对数确定平面内一点位置”的想法，从而把<b>几何</b>与<b>代数</b>统一起来，开创了解析几何。</p>
        <p class="text-muted">坐标系的意义：让“图形”可以用“方程”描述，让“几何关系”可以用“代数运算”解决——这是整个现代数学的重要思想。</p>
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
    <div class="study-title math-color">📖 锐角三角函数 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、三角函数的定义</h4>
        <div class="math-block">
          $\\sin A = \\frac{\\text{对边}}{\\text{斜边}}$<br>
          $\\cos A = \\frac{\\text{邻边}}{\\text{斜边}}$<br>
          $\\tan A = \\frac{\\text{对边}}{\\text{邻边}}$
        </div>
      </div>

      <div class="study-card">
        <h4>二、特殊角的三角函数值</h4>
        <div class="math-block">
          $\\sin 30° = \\frac{1}{2}$，$\\sin 45° = \\frac{\\sqrt{2}}{2}$，$\\sin 60° = \\frac{\\sqrt{3}}{2}$<br>
          $\\cos 30° = \\frac{\\sqrt{3}}{2}$，$\\cos 45° = \\frac{\\sqrt{2}}{2}$，$\\cos 60° = \\frac{1}{2}$<br>
          $\\tan 30° = \\frac{\\sqrt{3}}{3}$，$\\tan 45° = 1$，$\\tan 60° = \\sqrt{3}$
        </div>
      </div>

      <div class="study-card">
        <h4>三、互余两角的关系</h4>
        <div class="math-block">
          $\\sin A = \\cos(90° - A)$，$\\cos A = \\sin(90° - A)$<br>
          $\\tan A = \\frac{1}{\\tan(90° - A)}$
        </div>
      </div>

      <div class="study-card">
        <h4>四、解直角三角形的两种基本类型</h4>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li>已知<b>两边</b>：用勾股定理求第三边，再用三角函数求角。</li>
          <li>已知<b>一边一锐角</b>：用三角函数求其余两边。</li>
        </ul>
      </div>

      <div class="study-card full-width">
        <h4>五、高级思维扩展：利用三角函数测量高度</h4>
        <p class="text-muted">测量旗杆、楼房、塔的高度，是锐角三角函数的经典应用：</p>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size:0.95em; line-height:1.7;">
          🏗️ <b>仰角测高：</b>在距建筑物 $d$ 处测得仰角 $\\theta$，则高度 $h = d \\cdot \\tan\\theta$（若观测点有一定高度还需加上该高度）。<br>
          🚤 <b>方位与距离：</b>航海、测量中常借助方位角和三角函数确定目标位置。
        </div>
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
    <div class="study-title math-color">📖 弧长、扇形与圆锥 · 深度研讨与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、弧长公式</h4>
        <p class="text-muted">圆心角为 $n°$ 的弧长占圆周长的 $\\frac{n}{360}$：</p>
        <div class="math-block">$$l = \\frac{n\\pi r}{180}$$</div>
      </div>

      <div class="study-card">
        <h4>二、扇形面积公式</h4>
        <div class="math-block">$$S_{\\text{扇形}} = \\frac{n\\pi r^2}{360} = \\frac{1}{2}lr$$</div>
        <p class="text-muted">第二个形式可类比三角形面积 $\\frac{1}{2}\\times$底$\\times$高。</p>
      </div>

      <div class="study-card">
        <h4>三、圆锥的侧面展开图</h4>
        <p class="text-muted">圆锥侧面展开后是一个<b>扇形</b>：</p>
        <div class="math-block">
          扇形半径 = 母线 $L$<br>
          扇形弧长 = 底面周长 $2\\pi r$
        </div>
      </div>

      <div class="study-card">
        <h4>四、圆锥的侧面积与全面积</h4>
        <div class="math-block">
          侧面积 $S_{\\text{侧}} = \\pi r L$<br>
          全面积 $S_{\\text{全}} = \\pi r L + \\pi r^2$
        </div>
      </div>

      <div class="study-card full-width">
        <h4>五、高级思维扩展：割圆术与圆周率</h4>
        <p class="text-muted">古人通过不断把圆分割成更多扇形来逼近圆周率。刘徽的<b>割圆术</b>用正多边形逼近圆：“割之弥细，所失弥少”，祖冲之据此把 $\\pi$ 精确到 3.1415926 与 3.1415927 之间。</p>
        <p class="text-muted">扇形正是“把圆分割”的基本单元，弧长与面积公式本质上都是“按圆心角比例截取”的思想。</p>
      </div>
    </div>
  `
});
