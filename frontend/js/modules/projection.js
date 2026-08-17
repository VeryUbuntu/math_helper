/**
 * 投影与视图模块 — MathModules 注册
 *
 * 对应的后端 API: /api/projection
 * 后端 Python 模块: backend/projection.py
 */
MathModules.register({
  name: 'projection',
  label: '投影与视图',
  icon: '🧊',
  color: '#38A169',
  apiEndpoint: '/api/projection',
  calcBtnText: '生成三视图',
  calcBtnColor: '#38A169',

  inputs: [
    {
      id: 'shape',
      label: '立体图形 =',
      type: 'select',
      defaultValue: 'cube',
      options: [
        { value: 'cube', label: '正方体（cube）' },
        { value: 'cylinder', label: '圆柱（cylinder）' },
        { value: 'cone', label: '圆锥（cone）' },
        { value: 'sphere', label: '球（sphere）' },
        { value: 'tetrahedron', label: '三棱锥（tetrahedron）' }
      ]
    }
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
      shape: document.getElementById('input-projection-shape').value.trim()
    };
  },

  quickResultsFields: [
    {
      label: '立体图形：',
      resolve: (data) => data.shape || '-',
      colorStyle: '#38A169'
    },
    {
      label: '投影类型：',
      resolve: (data) => data.projection_type || '-'
    },
    {
      label: '三视图规律：',
      resolve: (data) => data.view_rule || '-'
    }
  ],

  // 自定义步骤渲染——显示详细的三视图分析
  renderSteps(data, config) {
    if (data.error) {
      return `<p class="step-line" style="color:#38A169;">${data.error}</p>`;
    }
    let html = '';
    if (data.steps && Array.isArray(data.steps)) {
      data.steps.forEach(step => {
        if (step === '') {
          html += '<br>';
        } else if (step.startsWith('【')) {
          html += `<p class="step-line" style="font-weight: bold; color: #38A169; margin-top: 12px;">${step}</p>`;
        } else if (step.startsWith('①') || step.startsWith('②') || step.startsWith('③')) {
          html += `<p class="step-line" style="padding-left: 20px;">${step}</p>`;
        } else {
          html += `<p class="step-line">${String(step).replace(/\\\//g, '/')}</p>`;
        }
      });
    }
    return html;
  },

  studyContent: `
    <div class="study-title" style="color:#38A169;">📖 投影与视图深度研讨</div>
    <div class="study-grid">

      <div class="study-card">
        <h4>一、投影的基本概念</h4>
        <p class="text-muted">一般地，用光线照射物体，在某个平面（地面、墙壁等）上得到的影子叫做物体的<b>投影</b>，照射光线叫做<b>投影线</b>，投影所在的平面叫做<b>投影面</b>。</p>
        <div class="math-block" style="text-align: center;">
          <b>平行投影：</b>由平行光线形成的投影。<br>
          <b>中心投影：</b>由同一点（点光源）发出的光线形成的投影。
        </div>
        <p class="text-muted">三视图采用的是<b>平行投影</b>中的正投影法——投影线垂直于投影面。</p>
      </div>

      <div class="study-card">
        <h4>二、三视图的构成</h4>
        <p class="text-muted">在正面内得到的由前向后观察物体的视图，叫做<b>主视图</b>；<br>
        在水平面内得到的由上向下观察物体的视图，叫做<b>俯视图</b>；<br>
        在侧面内得到的由左向右观察物体的视图，叫做<b>左视图</b>。</p>
        <div class="math-block" style="text-align: center; font-size:0.95em;">
          <b>三视图位置关系：</b><br>
          俯视图在主视图的正下方，<br>左视图在主视图的正右方。
        </div>
      </div>

      <div class="study-card">
        <h4>三、三视图的投影规律</h4>
        <p class="text-muted">三视图的"三等"对应关系：</p>
        <div class="math-block" style="color: #e53e3e; text-align: center; font-size: 1.1em;">
          <b>主视俯视<b style="color:#2b6cb0;">长对正</b><br>
          主视左视<b style="color:#2b6cb0;">高平齐</b><br>
          俯视左视<b style="color:#2b6cb0;">宽相等</b></b>
        </div>
        <p class="text-muted">口诀：<b>"长对正、高平齐、宽相等"</b> 是三视图绘制的核心法则。</p>
      </div>

      <div class="study-card">
        <h4>四、常见几何体的三视图</h4>
        <div class="math-block" style="font-size:0.9em;">
          <b>正方体：</b>三视图都是全等的正方形<br>
          <b>圆柱：</b>主、左视图为矩形，俯视图为圆<br>
          <b>圆锥：</b>主、左视图为等腰三角形，俯视图为圆+圆心<br>
          <b>球：</b>三视图都是等大的圆<br>
          <b>三棱锥：</b>三视图都是三角形（正四面体时）
        </div>
        <p class="text-muted"><i>注意：</i>当视图中有看不见的轮廓线时，要用<b>虚线</b>画出。</p>
      </div>

      <div class="study-card">
        <h4>五、由三视图还原几何体</h4>
        <p class="text-muted">中考重点题型——根据三视图判断原立体图形的形状：</p>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li>从主视图看出几何体的<b>高和长</b>，判断可能的形状</li>
          <li>从俯视图看出几何体的<b>底面形状</b></li>
          <li>从左视图看出几何体的<b>宽和高</b></li>
          <li>将三视图的信息综合起来，逐步<b>"拼凑"</b>出原立体图形的样子</li>
        </ul>
      </div>

      <div class="study-card full-width">
        <h4>六、中考/高考常见题型与解题技巧</h4>
        <ul class="bullet-list" style="font-size:0.95em;">
          <li><b>题型一：判断三视图</b> — 在正方体组合体中判断某个方向看到的形状，关键在于"遮挡关系"：后面的物体被前面的挡住。</li>
          <li><b>题型二：由三视图求几何体的表面积/体积</b> — 先还原几何体，再根据三视图中的尺寸标注进行计算。</li>
          <li><b>题型三：小正方体组合体的三视图</b> — 在网格纸上标出每个位置看到的"最高层数"，俯视图标数字法最为高效。</li>
          <li><b>题型四：投影的应用</b> — 利用相似三角形计算影长、建筑物高度等实际测量问题。</li>
        </ul>
      </div>

    </div>
  `
});