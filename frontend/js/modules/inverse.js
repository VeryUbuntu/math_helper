/**
 * 反比例函数模块 — MathModules 注册
 * 
 * 对应的后端 API: /api/inverse
 * 后端 Python 模块: backend/inverse.py
 */
MathModules.register({
  name: 'inverse',
  label: '反比例函数',
  icon: '🔹',
  color: '#d69e2e',
  apiEndpoint: '/api/inverse',
  calcBtnText: '生成双曲线',
  calcBtnColor: '#d69e2e',

  inputs: [
    { id: 'k', label: '比例系数 k =', defaultValue: '4', placeholder: '不能为0，支持分数' }
  ],

  quickResultsFields: [
    {
      label: '标准解析式：',
      resolve: (data) => data.equation || '-',
      colorStyle: '#d69e2e'
    },
    {
      label: '双曲线分支象限：',
      resolve: (data) => data.quadrant ? `第 ${data.quadrant} 象限` : '-'
    }
  ],

  studyContent: `
    <div class="study-title inverse-color">📖 反比例函数深度研讨与中考进阶</div>
    <div class="study-grid">
      
      <div class="study-card">
        <h4>一、待定系数法确定解析式</h4>
        <p class="text-muted">核心思想是<b>"有形必有数，点在图上代入成立"</b>。由于反比例函数 $y = \\frac{k}{x}$ 只有一个未知数 $k$，因此只需要<b>一组已知坐标</b>或一个几何条件：</p>
        <div class="math-block">
          基本步骤：<br>
          ① 设反比例函数解析式为 $y = \\frac{k}{x}$ ($k \\neq 0$)<br>
          ② 依据题意代入已知点 $P(x_0, y_0)$<br>
          ③ 计算得出 $k = x_0 \\cdot y_0$<br>
          ④ 写出最终解析式
        </div>
        <p class="text-muted"><i>例题：</i>若双曲线经过点 $A(-2, 3)$，则 $k = -2 \\times 3 = -6$，解析式为 $y = -\\frac{6}{x}$。</p>
      </div>

      <div class="study-card">
        <h4>二、复合形式系数的范围探究</h4>
        <p class="text-muted">中考重难点：探究表达式形如 $y = \\frac{k - 1}{x}$ 的图像性质：</p>
        <div class="math-block" style="text-align: center;">
          题型演练：在每一个象限内，$y$ 随 $x$ 的增大而减小。<br>求 $k$ 的取值范围。
        </div>
        <p class="text-muted"><b>思维拆解：</b></p>
        <ul class="bullet-list" style="font-size:0.9em;">
          <li>"$y$ 随 $x$ 的增大而减小"意味着双曲线分支在一、三象限，其<b>分子整体必须大于 0</b>。</li>
          <li>由此列出不等式：<span class="highlight-formula">$k - 1 > 0$</span> $\\implies$ <span class="highlight-formula">$k > 1$</span>。</li>
        </ul>
      </div>

      <div class="study-card">
        <h4>三、几何性质：k 的面积不变性</h4>
        <p class="text-muted">在双曲线上任取一点 $P(x, y)$，向两坐标轴作垂线，所围成的<b>矩形面积</b>恒定不变：</p>
        <div class="math-block" style="text-align: center; color: #e53e3e; font-size: 1.1em;">$$S_{\\text{矩形}} = |x \\cdot y| = |k|$$</div>
        <p class="text-muted">若连接 $PO$ 与坐标轴围成<b>直角三角形</b>，则其面积恒有：</p>
        <div class="math-block" style="text-align: center; color: #2b6cb0; font-size: 1.1em;">$$S_{\\text{三角形}} = \\frac{1}{2}|k|$$</div>
      </div>

      <div class="study-card">
        <h4>反比例函数的对称性定理</h4>
        <p class="text-muted">反比例函数图像 $y = \\frac{k}{x}$ 具有极强的几何对称美，它既是<b>中心对称图形</b>，又是<b>轴对称图形</b>：</p>
        <div class="math-block">
          • <b>中心对称：</b>关于<b>坐标原点 $O(0,0)$</b> 成中心对称。<br>
          &nbsp;&nbsp;若点 $A(x_1, y_1)$ 在双曲线上，则其关于原点的对称点 $A'(-x_1, -y_1)$ 也必然在双曲线上。<br><br>
          • <b>轴对称：</b>共有两条对称轴，分别是直线 <span class="highlight-formula">$y = x$</span> 和 <span class="highlight-formula">$y = -x$</span>。
        </div>
        <p class="text-muted"><b>中考经典考点（双曲线与直线的交点）：</b><br>
        任何一条过原点的直线 $y = mx$ 与双曲线 $y = \\frac{k}{x}$ 若有交点，必有两个交点，且这两个交点<b>关于原点中心对称</b>。在几何综合压轴题中，这个性质常用来一秒判定平行四边形或中心对称全等三角形。</p>
      </div>

      <div class="study-card">
        <h4>四、实际生活中的反比例应用</h4>
        <p class="text-muted">当两个量之间的<b>乘积是一个固定不变的常数</b>时，它们就构成反比例关系：</p>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li><b>行程问题：</b>总路程 $S$ 固定的情况下，速度 $v$ 与时间 $t$ 互为反比例：$v = \\frac{S}{t}$。</li>
          <li><b>杠杆平衡：</b>阻力 $\\times$ 阻力臂 = 动力 $\\times$ 动力臂。施加的力 $F$ 与力臂 $L$ 互为反比例：$F = \\frac{W}{L}$。</li>
        </ul>
      </div>

      <div class="study-card full-width">
        <h4>五、高级思维扩展：列车运行状态综合函数模型（分段函数）</h4>
        <p class="text-muted">在现实工程和中考综合压轴题中，物体的运动状态往往由<b>多种函数分段组合</b>而成。以下是列车从"静止到下一个站台停靠"的完整全景数学模型建模（以<b>【速度-时间图像 $v-t$】</b>为例）：</p>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size: 0.95em; line-height: 1.6;">
          📍 <b>阶段 ①：静止状态</b> &nbsp;• $v = 0$<br>
          📍 <b>阶段 ②：匀加速启动阶段</b> &nbsp;• 正比例函数 $v = kx$ ($k>0$)<br>
          📍 <b>阶段 ③：高速匀速巡航阶段</b> &nbsp;• 常数函数 $v = C$<br>
          📍 <b>阶段 ④：制动减速阶段（引入反比例函数或二次函数变体）</b> &nbsp;• 模拟空气阻力制动下的非线性速度迅速衰减。<br>
          📍 <b>阶段 ⑤：进站精准停靠</b> &nbsp;• 速度归零 $v = 0$。
        </div>
      </div>

    </div>
  `
});