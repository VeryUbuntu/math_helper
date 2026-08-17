/**
 * ============================================================
 *  一级学科分类注册 — 平台化两级标签
 * ============================================================
 *  新增学科只需在此添加一行 MathModules.registerCategory({...})，
 *  核心框架代码（app.js）无需改动。
 */

// 学科一：解析几何与函数（现有 6 个模块默认归属）
MathModules.registerCategory({
  name: 'geometry',
  label: '解析几何与函数',
  icon: '📐',
  color: '#3182ce'
});

// 学科二：矩阵与线性代数
MathModules.registerCategory({
  name: 'linear_algebra',
  label: '矩阵与线性代数',
  icon: '🧮',
  color: '#805ad5'
});

// 学科三：微积分（预留占位，显示"建设中"）
MathModules.registerCategory({
  name: 'calculus',
  label: '微积分',
  icon: '∫',
  color: '#dd6b20',
  placeholder: true
});
