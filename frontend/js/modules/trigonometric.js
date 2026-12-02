/**
 * 三角函数模块 — MathModules 注册
 *
 * 对应的后端 API: /api/trigonometric
 * 后端 Python 模块: backend/trigonometric.py
 */
MathModules.register({
  name: 'trigonometric',
  label: '三角函数',
  icon: '📊',
  color: '#9f7aea',
  apiEndpoint: '/api/trigonometric',
  calcBtnText: '绘制函数图像',
  calcBtnColor: '#9f7aea',

  inputs: [
    {
      id: 'func',
      label: '函数类型 =',
      type: 'select',
      defaultValue: 'sin',
      options: [
        { value: 'sin', label: 'sin（正弦）' },
        { value: 'cos', label: 'cos（余弦）' },
        { value: 'tan', label: 'tan（正切）' }
      ]
    },
    { id: 'A', label: '振幅 A =', defaultValue: '1', placeholder: '振幅' },
    { id: 'omega', label: '角频率 ω =', defaultValue: '1', placeholder: '角频率' },
    { id: 'phi', label: '初相 φ =', defaultValue: '0', placeholder: '初相（弧度）' }
  ],

  // 自定义验证——下拉选择无需数字验证
  validateInput(inputEl) {
    if (inputEl.tagName === 'SELECT') {
      return true;
    }
    return undefined;
  },

  // 自定义请求体构建
  buildRequestBody(inputs) {
    return {
      func: document.getElementById('input-trigonometric-func').value.trim(),
      A: MathModules.parseFraction(document.getElementById('input-trigonometric-A').value),
      omega: MathModules.parseFraction(document.getElementById('input-trigonometric-omega').value),
      phi: MathModules.parseFraction(document.getElementById('input-trigonometric-phi').value)
    };
  },

  quickResultsFields: [
    {
      label: '函数解析式：',
      resolve: (data) => data.equation || '-',
      colorStyle: '#9f7aea'
    },
    {
      label: '周期 T：',
      resolve: (data) => data.period || '-'
    },
    {
      label: '振幅：',
      resolve: (data) => data.amplitude || '-'
    }
  ],

  // 自定义核心指标渲染
  renderQuickResults(data, config) {
    if (data.error) {
      return `<p style="color: #9f7aea; font-weight: bold;">${data.error}</p>`;
    }
    const defaultRender = config.quickResultsFields ? (function() {
      let html = '';
      config.quickResultsFields.forEach(field => {
        const val = field.resolve(data);
        html += `<p>${field.label}<span class="roots-text" ${field.colorStyle ? `style="color:${field.colorStyle}"` : ''}>${val}</span></p>`;
      });
      return html;
    })() : '';
    return defaultRender;
  },

  // 自定义步骤渲染
  renderSteps(data, config) {
    if (data.error) {
      return `<p class="step-line" style="color:#9f7aea;">${data.error}</p>`;
    }
    let html = '';
    if (data.steps && Array.isArray(data.steps)) {
      data.steps.forEach(step => {
        html += `<p class="step-line">${String(step).replace(/\\\//g, '/')}</p>`;
      });
    }
    return html;
  },

  studyContent: `
    <div class="study-title trig-color">📖 三角函数图像与性质深度研讨</div>
    <div class="study-grid">

      <div class="study-card">
        <h4>一、三角函数的基本形式</h4>
        <p class="text-muted">正弦型函数的一般形式，通过三个参数控制图像变换：</p>
        <div class="math-block" style="text-align: center; font-size: 1.1em;">
          $$y = A \\cdot \\sin(\\omega x + \\varphi) + b$$
        </div>
        <ul class="bullet-list">
          <li><b>$A$ （振幅）</b>：决定波峰与波谷的高度，$A > 0$ 时图像沿 $y$ 轴方向伸缩。</li>
          <li><b>$\\omega$ （角频率）</b>：决定振动的快慢，周期 $T = \\frac{2\\pi}{\\omega}$。</li>
          <li><b>$\\varphi$ （初相）</b>：决定图像沿 $x$ 轴方向的平移量。</li>
          <li><b>$b$ （纵向偏移）</b>：决定图像整体的上下平移。</li>
        </ul>
      </div>

      <div class="study-card">
        <h4>二、三种基本三角函数的图像特征</h4>
        <div class="math-block" style="font-size:0.95em;">
          <b>$y = \\sin x$</b>：奇函数，周期 $2\\pi$，值域 $[-1, 1]$，过原点 $(0,0)$。<br>
          <b>$y = \\cos x$</b>：偶函数，周期 $2\\pi$，值域 $[-1, 1]$，过点 $(0,1)$。<br>
          <b>$y = \\tan x$</b>：奇函数，周期 $\\pi$，值域 $\\mathbb{R}$，有垂直渐近线 $x = \\frac{\\pi}{2} + k\\pi$。
        </div>
      </div>

      <div class="study-card">
        <h4>三、五点作图法（$\\sin x$ 和 $\\cos x$）</h4>
        <p class="text-muted">在一个周期区间内选取五个关键点，即可快速画出正弦/余弦函数的草图：</p>
        <div class="math-block">
          <b>正弦函数 $y = \\sin x$ 在一个周期 $[0, 2\\pi]$ 上的五点：</b><br>
          $(0, 0)$ → $(\\frac{\\pi}{2}, 1)$ → $(\\pi, 0)$ → $(\\frac{3\\pi}{2}, -1)$ → $(2\\pi, 0)$
        </div>
        <p class="text-muted"><b>口诀：</b>"两头零，中间峰谷，跨过 $\\pi$ 归零"。</p>
      </div>

      <div class="study-card">
        <h4>四、三角恒等变换常用公式</h4>
        <div class="math-block" style="font-size:0.9em;">
          <b>和差角公式：</b><br>
          $\\sin(\\alpha \\pm \\beta) = \\sin\\alpha\\cos\\beta \\pm \\cos\\alpha\\sin\\beta$<br>
          $\\cos(\\alpha \\pm \\beta) = \\cos\\alpha\\cos\\beta \\mp \\sin\\alpha\\sin\\beta$<br><br>
          <b>倍角公式：</b><br>
          $\\sin 2\\alpha = 2\\sin\\alpha\\cos\\alpha$<br>
          $\\cos 2\\alpha = \\cos^2\\alpha - \\sin^2\\alpha = 2\\cos^2\\alpha - 1 = 1 - 2\\sin^2\\alpha$
        </div>
      </div>

      <div class="study-card full-width">
        <h4>五、高级应用：简谐运动与波的叠加</h4>
        <p class="text-muted">三角函数是描述周期性现象的核心数学工具，在物理学中有着广泛的应用：</p>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size: 0.95em; line-height: 1.6;">
          📍 <b>简谐运动方程：</b><br>
          &nbsp;&nbsp;&nbsp;&nbsp;位移：$x(t) = A\\cos(\\omega t + \\varphi)$<br>
          &nbsp;&nbsp;&nbsp;&nbsp;速度：$v(t) = -\\omega A\\sin(\\omega t + \\varphi)$<br>
          &nbsp;&nbsp;&nbsp;&nbsp;加速度：$a(t) = -\\omega^2 A\\cos(\\omega t + \\varphi) = -\\omega^2 x(t)$<br><br>
          📍 <b>波的叠加原理（干涉）：</b><br>
          &nbsp;&nbsp;&nbsp;&nbsp;两列同频率、同方向的波相遇时，合位移为各分位移的矢量和：<br>
          &nbsp;&nbsp;&nbsp;&nbsp;$y_{\\text{合}} = y_1 + y_2 = A_1\\sin(\\omega t + \\varphi_1) + A_2\\sin(\\omega t + \\varphi_2)$
        </div>
      </div>

      <div class="study-card full-width">
        <h4>六、中考/高考常见题型与解题技巧</h4>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li><b>题型一：已知函数图像求解析式</b> — 观察周期 $T$ 求 $\\omega$，观察最值求 $A$，代入特殊点求 $\\varphi$。</li>
          <li><b>题型二：图像变换</b> — 牢记先平移后伸缩（或先伸缩后平移），注意变换顺序对 $\\varphi$ 的影响。</li>
          <li><b>题型三：性质综合</b> — 结合三角恒等变换将复杂表达式化为 $y = A\\sin(\\omega x + \\varphi) + b$ 的标准形式再求解。</li>
          <li><b>题型四：<i>（高考）</i> 导数与三角函数交汇</b> — 利用三角函数的周期性、有界性和导数符号判断极值点。</li>
        </ul>
      </div>

    </div>
  `
});