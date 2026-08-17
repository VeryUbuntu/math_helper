/**
 * 圆的几何模块 — MathModules 注册
 * 
 * 对应的后端 API: /api/circle
 * 后端 Python 模块: backend/circle.py
 */
MathModules.register({
  name: 'circle',
  label: '圆的几何',
  icon: '🟢',
  color: '#48bb78',
  apiEndpoint: '/api/circle',
  calcBtnText: '生成圆',
  calcBtnColor: '#48bb78',

  inputs: [
    { id: 'x0', label: '圆心 X₀ =', defaultValue: '0', placeholder: '圆心横坐标' },
    { id: 'y0', label: '圆心 Y₀ =', defaultValue: '0', placeholder: '圆心纵坐标' },
    { id: 'r', label: '半径 r =', defaultValue: '4', placeholder: '半径（>0）' }
  ],

  quickResultsFields: [
    {
      label: '标准方程：',
      resolve: (data) => data.equation || '-',
      colorStyle: '#48bb78'
    },
    {
      label: '圆心：',
      resolve: (data) => data.center || '-'
    },
    {
      label: '半径 r：',
      resolve: (data) => data.radius || '-'
    }
  ],

  studyContent: `
    <div class="study-title circle-color">📖 圆的解析几何性质研究与中考进阶</div>
    <div class="study-grid">
      <div class="study-card">
        <h4>一、圆的经典解析方程组</h4>
        <p class="text-muted">圆可以视为<b>平面内到定点的距离等于定长的点的集合</b>。在解析几何中通常有两种表达形式：</p>
        <div class="math-block">
          <b>标准方程：</b>$$(x - x_0)^2 + (y - y_0)^2 = r^2$$
          <span style="font-size:0.9em; font-weight:normal; color:#4a5568;">（可直观读出圆心 $(x_0, y_0)$ 与半径 $r$）</span><br><br>
          <b>一般方程：</b>$$x^2 + y^2 + Dx + Ey + F = 0$$
          <span style="font-size:0.9em; font-weight:normal; color:#4a5568;">（充要条件：$D^2 + E^2 - 4F > 0$，其中圆心为 $(-\\frac{D}{2}, -\\frac{E}{2})$，半径 $r = \\frac{1}{2}\\sqrt{D^2+E^2-4F}$）</span>
        </div>
      </div>

      <div class="study-card">
        <h4>二、待定系数法确定圆的方程</h4>
        <p class="text-muted">确定一个圆需要<b>三个独立条件</b>（即三个未知数）。通常遵循以下基本思维路径：</p>
        <div class="math-block">
          ① 若已知条件与<b>圆心、半径</b>密切相关 $\\implies$ 设标准方程。<br>
          ② 若已知条件是<b>任意不共线三点</b>坐标 $\\implies$ 设一般方程。<br>
          ③ 代入三点坐标，建立关于 $D, E, F$ 的三元一次方程组并求解。
        </div>
      </div>

      <div class="study-card">
        <h4>三、点/直线与圆的位置关系与判定</h4>
        <p class="text-muted">核心策略是<b>通过"点到直线的距离 $d$"与"半径 $r$"的大小关系</b>来进行量化判定：</p>
        <div class="math-block">
          设圆心到直线 $Ax+By+C=0$ 的距离为 $d = \\frac{|Ax_0 + By_0 + C|}{\\sqrt{A^2 + B^2}}$：<br>
          • <b>$d > r \\iff$ 相离</b> （$\\Delta < 0$）<br>
          • <b>$d = r \\iff$ 相切</b> （$\\Delta = 0$）<br>
          • <b>$d < r \\iff$ 相交</b> （$\\Delta > 0$）
        </div>
        <p class="text-muted"><b>切线判定：</b>经过半径外端并且垂直于这条半径的直线是圆的切线。</p>
      </div>

      <div class="study-card">
        <h4>四、几何性质核心：垂径定理简构</h4>
        <p class="text-muted">垂直于弦的直径<b>平分这条弦</b>，并且平分弦所对的两条弧。它是沟通解析几何与传统初等几何的桥梁：</p>
        <div class="math-block" style="text-align: center;">
          弦长公式：$$L_{\\text{弦长}} = 2\\sqrt{r^2 - d^2}$$
        </div>
        <p class="text-muted">在涉及"直线截圆所得弦长"时，往往优先构造由<b>半径 $r$、弦心距 $d$、半弦长 $\\frac{L}{2}$</b> 组成的直角三角形进行勾股定理求解。</p>
      </div>

      <div class="study-card full-width">
        <h4>五、高级思维扩展：物理学中的圆运动状态与抛体临界边界</h4>
        <p class="text-muted">"圆"不仅是数学上的美妙曲线，在经典力学与现代工程中，它代表了最基础的约束边界：</p>
        <div class="math-block" style="font-family: inherit; font-weight: normal; font-size: 0.95em; line-height: 1.6;">
          🎯 <b>模型 ①：最高点脱离临界（垂直面圆周运动）</b><br>
          &nbsp;&nbsp;&nbsp;&nbsp;• <b>物理建模：</b>小球在轻绳约束下在垂直平面内做圆周运动，在最高点能够不掉下来的临界条件是轻绳拉力 $T = 0$，此时重力完全充当向心力：$mg = m\\frac{v^2}{r} \\implies v_{\\text{临界}} = \\sqrt{gr}$。<br><br>
          🎯 <b>模型 ②：平抛运动碰撞圆弧边界</b><br>
          &nbsp;&nbsp;&nbsp;&nbsp;• <b>物理建模：</b>从圆心平抛一小球，求其撞击在圆形管道壁上的落点坐标。通过联立抛物线方程 $y = \\frac{g}{2v_0^2}x^2$ 与圆方程 $(x-x_0)^2 + (y-y_0)^2 = r^2$ 的交点进行精确求解。
        </div>
      </div>
    </div>
  `
});