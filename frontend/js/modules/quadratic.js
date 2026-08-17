/**
 * 二次函数模块 — MathModules 注册
 * 
 * 对应的后端 API: /api/quadratic
 * 后端 Python 模块: backend/quadratic.py
 */
MathModules.register({
  name: 'quadratic',
  label: '二次函数',
  icon: '📐',
  color: '#3182ce',
  apiEndpoint: '/api/quadratic',
  calcBtnText: '计算二次函数',

  inputs: [
    { id: 'a', label: 'a =', defaultValue: '1', placeholder: '二次项系数' },
    { id: 'b', label: 'b =', defaultValue: '-2', placeholder: '一次项系数' },
    { id: 'c', label: 'c =', defaultValue: '-3', placeholder: '常数项' }
  ],

  // 核心指标字段
  quickResultsFields: [
    {
      label: '方程的根：',
      resolve: (data) => data.roots ? data.roots.join(' , ') : '无',
      colorStyle: '#2b6cb0'
    },
    {
      label: '抛物线顶点：',
      resolve: (data) => data.vertex ? `(${data.vertex.x_str}, ${data.vertex.y_str})` : '-'
    }
  ],

  // 学习内容（保持原 HTML 中二次函数研讨部分）
  studyContent: `
    <div class="study-title math-color">📖 二次函数深度研讨与中考进阶</div>
    <div class="study-grid">
      
      <div class="study-card">
        <h4>一、二次函数的三种核心解析式</h4>
        <p class="text-muted">在解析几何中，根据已知条件选择合适的表达式能让计算事半功倍：</p>
        <div class="math-block">
          • <b>一般式：</b>$y = ax^2 + bx + c$ （$a \neq 0$，常用于已知任意三点）<br>
          • <b>顶点式：</b>$y = a(x - h)^2 + k$ （已知顶点坐标 $(h, k)$ 或对称轴时优先）<br>
          • <b>交点式：</b>$y = a(x - x_1)(x - x_2)$ （已知与 $x$ 轴的两个交点时优先）
        </div>
      </div>

      <div class="study-card">
        <h4>二、对称性、韦达定理与根的判别式</h4>
        <p class="text-muted">抛物线是轴对称图形，其核心代数特征如下：</p>
        <div class="math-block">
          对称轴方程：$$x = -\\frac{b}{2a}$$
          根的判别式：$$\\Delta = b^2 - 4ac$$
          韦达定理：$$x_1 + x_2 = -\\frac{b}{a}, \\quad x_1 \\cdot x_2 = \\frac{c}{a}$$
        </div>
        <p class="text-muted"><b>口诀：</b>平移变换遵从"左加右减（自变量），上加下减（因变量）"。</p>
      </div>

      <div class="study-card">
        <h4>三、最值定理与开口方向的判定</h4>
        <p class="text-muted">二次函数的最值决定了区间的边界性质：</p>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li>当 <span class="highlight-formula">$a > 0$</span> 时，抛物线开口向上，函数有<b>最小值</b>：$y_{\\text{min}} = \\frac{4ac - b^2}{4a}$。</li>
          <li>当 <span class="highlight-formula">$a < 0$</span> 时，抛物线开口向下，函数有<b>最大值</b>：$y_{\\text{max}} = \\frac{4ac - b^2}{4a}$。</li>
        </ul>
        <p class="text-muted"><i>中考提醒：</i>在实际应用题中，必须高度注意自变量 $x$ 的<b>实际取值范围约束</b>。</p>
      </div>

      <div class="study-card">
        <h4>四、现实世界中的抛物线应用模型</h4>
        <p class="text-muted">二次函数是解决最优化问题和自然轨迹的黄金工具：</p>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li><b>最大利润问题：</b>销售利润 = (单件售价 - 单件成本) $\\times$ 销售量。通过建立二次函数求顶点坐标即可锁定最大收益。</li>
          <li><b>建筑工程：</b>悬索桥的承重缆绳在重力均匀分布时，其下垂的几何轮廓呈现完美的抛物线。</li>
        </ul>
      </div>

      <div class="study-card full-width">
        <h4>五、高级思维扩展：经典力学中的斜抛运动全景函数模型</h4>
        <p class="text-muted">在物理学中，不计空气阻力时，任何物体以初速度 $v_0$、仰角 $\\theta$ 斜抛出去的运动轨迹，都是一个完美的二次函数抛物线：</p>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size: 0.95em; line-height: 1.6;">
          📍 <b>参数方程拆解：</b><br>
          &nbsp;&nbsp;&nbsp;&nbsp;• 水平方向（匀速直线运动）：$x = (v_0\\cos\\theta)t$<br>
          &nbsp;&nbsp;&nbsp;&nbsp;• 竖直方向（匀减速直线运动）：$y = (v_0\\sin\\theta)t - \\frac{1}{2}gt^2$<br>
          📍 <b>消去时间参数 $t$ 得到的轨迹解析式：</b><br>
          <div style="text-align:center; margin: 10px 0; font-weight: bold; color: #e53e3e; font-size: 1.15em;">
            $$y = (\\tan\\theta)x - \\frac{g}{2v_0^2\\cos^2\\theta}x^2$$
          </div>
          &nbsp;&nbsp;&nbsp;&nbsp;• <b>解析几何对应：</b>对应一般式 $y = ax^2 + bx + c$，其中 $a = -\\frac{g}{2v_0^2\\cos^2\\theta} < 0$（开口向下），$b = \\tan\\theta$，$c = 0$（过原点）。可据此完美求出射程与最大飞行高度。
        </div>
      </div>

    </div>
  `
});