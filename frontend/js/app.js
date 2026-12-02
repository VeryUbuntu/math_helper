/**
 * ============================================================
 *  解析几何与函数交互工作站 — 前端核心引擎
 *  MathModules 模块化注册与管理框架
 * ============================================================
 * 
 *  用法：每个模块只需调用 MathModules.register({...}) 注册配置，
 *  框架自动生成标签页、输入面板、结果渲染和学习内容区域。
 *  
 *  新增一个模块只需：
 *    1. 在 js/modules/xxx.js 中调用 MathModules.register({...})
 *    2. 在 index.html 中 <script src="js/modules/xxx.js"></script>
 *    3. 如有需要，在 backend/ 中添加对应的 Python 模块和路由
 */

const MathModules = (function() {

  // ---------- 内部状态 ----------
  const modules = {};           // 所有已注册模块 { name: config }
  const order = [];             // 模块注册顺序
  const categories = {};        // 所有已注册一级学科 { name: config }
  const categoryOrder = [];     // 一级学科注册顺序
  let currentModule = null;     // 当前激活的模块名
  let activeCategory = null;    // 当前激活的一级学科名
  let isCalculating = false;    // 是否正在计算中

  // 默认一级学科分类 — 现有模块不指定 category 时统一归入
  const DEFAULT_CATEGORY = {
    name: 'geometry',
    label: '解析几何与函数',
    icon: '📐',
    color: '#3182ce'
  };

  // =====================================================================
  //  通知系统 — 替代原生 alert()
  // =====================================================================
  const Notifications = {
    _container: null,

    init() {
      this._container = document.getElementById('notification-container');
      if (!this._container) {
        this._container = document.createElement('div');
        this._container.id = 'notification-container';
        document.body.appendChild(this._container);
      }
    },

    /**
     * 显示通知
     * @param {string} message - 消息内容
     * @param {'error'|'success'|'warning'|'info'} type - 类型
     */
    show(message, type = 'info') {
      if (!this._container) this.init();

      const el = document.createElement('div');
      el.className = `notification notif-${type}`;
      el.textContent = message;
      this._container.appendChild(el);

      // 4 秒后自动移除
      setTimeout(() => {
        if (el.parentNode) el.parentNode.removeChild(el);
      }, 4000);
    },

    error(msg) { this.show(msg, 'error'); },
    success(msg) { this.show(msg, 'success'); },
    warning(msg) { this.show(msg, 'warning'); },
    info(msg) { this.show(msg, 'info'); }
  };

  // =====================================================================
  //  暗色模式
  // =====================================================================
  const DarkMode = {
    _key: 'math_helper_dark_mode',

    init() {
      const toggleBtn = document.getElementById('dark-mode-toggle');
      if (!toggleBtn) return;

      // 恢复上次的主题设置
      const saved = localStorage.getItem(this._key);
      if (saved === 'true') {
        document.body.classList.add('dark-mode');
        this._updateIcon(true);
      }

      toggleBtn.addEventListener('click', () => {
        const isDark = document.body.classList.toggle('dark-mode');
        localStorage.setItem(this._key, isDark);
        this._updateIcon(isDark);
        Notifications.info(isDark ? '已切换为暗色模式 🌙' : '已切换为亮色模式 ☀️');
      });
    },

    _updateIcon(isDark) {
      const moon = document.querySelector('.icon-moon');
      const sun = document.querySelector('.icon-sun');
      if (moon) moon.style.display = isDark ? 'none' : 'inline';
      if (sun) sun.style.display = isDark ? 'inline' : 'none';
    }
  };

  // =====================================================================
  //  输入验证
  // =====================================================================
  const InputValidator = {
    /**
     * 验证单个输入框的值
     * 如果模块有自定义 validateInput 函数，则使用它；
     * 否则按默认数字格式验证。
     * @param {HTMLInputElement} inputEl - 输入框元素
     * @param {string} moduleName - 所属模块名
     * @returns {boolean} 是否有效
     */
    validateInput(inputEl, moduleName) {
      // 清除之前的状态
      this._clearState(inputEl);

      const mod = modules[moduleName];

      // 如果模块定义了自定义验证函数，优先使用
      if (mod && typeof mod.validateInput === 'function') {
        const result = mod.validateInput(inputEl, moduleName);
        // 返回 true → 验证通过
        if (result === true) {
          this._setSuccess(inputEl);
          return true;
        }
        // 返回字符串 → 验证失败，用该字符串作为错误提示
        if (typeof result === 'string') {
          this._setError(inputEl, result);
          return false;
        }
        // 返回 undefined/null → 略过自定义验证，走默认数字验证
        // 继续往下执行默认逻辑
      }

      // 矩阵 / 向量输入：前端仅做非空校验，格式合法性交给后端解析
      const inp = mod && mod.inputs ? mod.inputs.find(i => `input-${moduleName}-${i.id}` === inputEl.id) : null;
      // 可选字段：留空时直接通过（如"目标向量 β（可选）"）
      if (inp && inp.optional && !inputEl.value.trim()) {
        this._setSuccess(inputEl);
        return true;
      }
      const isMatrix = inputEl.tagName === 'TEXTAREA' || (inp && inp.type === 'matrix');
      const isVector = inp && inp.type === 'vector';
      if (isMatrix || isVector) {
        if (!inputEl.value.trim()) {
          this._setError(inputEl, isMatrix ? '请输入矩阵数据' : '请输入向量数据');
          return false;
        }
        this._setSuccess(inputEl);
        return true;
      }

      // 默认数字验证
      const val = inputEl.value.trim();
      if (!val) {
        this._setError(inputEl, '请输入数值');
        return false;
      }

      const parsed = this._tryParse(val);
      if (parsed === null || isNaN(parsed)) {
        this._setError(inputEl, '请输入有效数字（如 3/4, 0.5）');
        return false;
      }

      this._setSuccess(inputEl);
      return true;
    },

    /**
     * 验证模块的所有输入
     * @param {string} moduleName - 模块名
     * @returns {boolean} 是否全部有效
     */
    validateAll(moduleName) {
      const mod = modules[moduleName];
      if (!mod) return false;

      let allValid = true;
      mod.inputs.forEach(inp => {
        const el = document.getElementById(`input-${moduleName}-${inp.id}`);
        if (el) {
          if (!this.validateInput(el, moduleName)) {
            allValid = false;
          }
        }
      });
      return allValid;
    },

    _tryParse(val) {
      if (val.includes('/')) {
        const parts = val.split('/');
        if (parts.length === 2) {
          return parseFloat(parts[0]) / parseFloat(parts[1]);
        }
      }
      return parseFloat(val);
    },

    _setError(el, hint) {
      el.classList.add('input-error');
      // 查找或创建错误提示
      let errEl = el.parentNode.querySelector('.input-error-text');
      if (!errEl) {
        errEl = document.createElement('small');
        errEl.className = 'input-error-text';
        errEl.style.cssText = 'color: var(--error-color); font-size: 0.75em; margin-top: 2px; display: block;';
        el.parentNode.appendChild(errEl);
      }
      errEl.textContent = hint;
    },

    _setSuccess(el) {
      el.classList.add('input-success');
      // 移除错误提示
      const errEl = el.parentNode.querySelector('.input-error-text');
      if (errEl) errEl.remove();
    },

    _clearState(el) {
      el.classList.remove('input-error', 'input-success');
      const errEl = el.parentNode.querySelector('.input-error-text');
      if (errEl) errEl.remove();
    },

    /** 清除指定模块所有输入的验证状态 */
    clearAll(moduleName) {
      const mod = modules[moduleName];
      if (!mod) return;
      mod.inputs.forEach(inp => {
        const el = document.getElementById(`input-${moduleName}-${inp.id}`);
        if (el) this._clearState(el);
      });
    }
  };

  // ---------- 工具函数 ----------

  /** 解析分数输入（支持 "3/4"、"0.5" 等格式） */
  function parseFraction(val) {
    val = val.trim();
    if (val.includes('/')) {
      const parts = val.split('/');
      return parseFloat(parts[0]) / parseFloat(parts[1]);
    }
    return parseFloat(val);
  }

  /**
   * 将二维数组矩阵渲染为 HTML 表格（供矩阵/向量模块使用）
   * @param {Array<Array<string|number>>} matrix - 二维数组
   * @returns {string} HTML 字符串
   */
  function matrixToHTML(matrix) {
    if (!matrix || !Array.isArray(matrix) || matrix.length === 0) return '';
    const rows = matrix.map(row => {
      const cells = (Array.isArray(row) ? row : [row]).map(cell => `<td>${cell}</td>`).join('');
      return `<tr>${cells}</tr>`;
    }).join('');
    return `<table class="matrix-table"><tbody>${rows}</tbody></table>`;
  }

  /** 触发 MathJax 重新渲染 */
  function triggerMathJax() {
    if (window.MathJax && window.MathJax.typesetPromise) {
      window.MathJax.typesetPromise()
        .then(() => console.log('[MathModules] MathJax 动态渲染成功'))
        .catch(err => console.warn('[MathModules] MathJax 延迟处理:', err.message));
    }
  }

  /** SVG 交互缩放与拖拽 */
  function setupInteractiveZoom() {
    const plotBox = document.querySelector('.image-box');
    if (!plotBox) return;

    const container = document.getElementById('plot-container');
    if (!container) return;

    const svg = container.querySelector('svg');
    if (!svg) return;

    let scale = 1;
    let isDragging = false;
    let startX, startY, translateX = 0, translateY = 0;

    // 清除旧监听
    if (plotBox._zoomHandler) {
      plotBox.removeEventListener('wheel', plotBox._zoomHandler);
    }
    if (plotBox._pointerHandler) {
      plotBox.removeEventListener('mousedown', plotBox._pointerHandler);
    }
    if (window._moveHandler) {
      window.removeEventListener('mousemove', window._moveHandler);
    }
    if (window._upHandler) {
      window.removeEventListener('mouseup', window._upHandler);
    }

    const zoomHandler = function(e) {
      e.preventDefault();
      scale += e.deltaY < 0 ? 0.05 : -0.05;
      scale = Math.min(Math.max(0.4, scale), 6);
      svg.style.transform = `translate(${translateX}px, ${translateY}px) scale(${scale})`;
    };

    const pointerHandler = function(e) {
      isDragging = true;
      startX = e.clientX - translateX;
      startY = e.clientY - translateY;
    };

    const moveHandler = function(e) {
      if (!isDragging) return;
      translateX = e.clientX - startX;
      translateY = e.clientY - startY;
      svg.style.transform = `translate(${translateX}px, ${translateY}px) scale(${scale})`;
    };

    const upHandler = function() {
      isDragging = false;
    };

    plotBox._zoomHandler = zoomHandler;
    plotBox._pointerHandler = pointerHandler;
    window._moveHandler = moveHandler;
    window._upHandler = upHandler;

    plotBox.addEventListener('wheel', zoomHandler, { passive: false });
    plotBox.addEventListener('mousedown', pointerHandler);
    window.addEventListener('mousemove', moveHandler);
    window.addEventListener('mouseup', upHandler);
  }

  /**
   * 默认的核心指标渲染器
   */
  function defaultRenderQuickResults(data, config) {
    let html = '';
    if (config.quickResultsFields) {
      config.quickResultsFields.forEach(field => {
        const val = field.resolve(data);
        if (field.html) {
          html += val;
        } else {
          html += `<p>${field.label}<span class="roots-text" ${field.colorStyle ? `style="color:${field.colorStyle}"` : ''}>${val}</span></p>`;
        }
      });
    }
    return html;
  }

  /**
   * 默认的步骤渲染（简单的 <p> 列表）
   */
  function defaultRenderSteps(data) {
    let html = '';
    if (data.steps && Array.isArray(data.steps)) {
      data.steps.forEach(step => {
        html += `<p class="step-line">${String(step).replace(/\\\//g, '/')}</p>`;
      });
    }
    return html;
  }

  /**
   * 设置按钮加载状态
   */
  function setCalcButtonLoading(name, isLoading) {
    const panel = document.getElementById(`panel-${name}`);
    if (!panel) return;

    const btn = panel.querySelector('.calc-btn');
    if (!btn) return;

    if (isLoading) {
      btn.classList.add('loading');
      // 添加 spinner 元素
      const spinner = document.createElement('span');
      spinner.className = 'btn-spinner';
      btn.appendChild(spinner);
      // 包装文字
      const text = btn.querySelector('.btn-text') || (() => {
        const t = document.createElement('span');
        t.className = 'btn-text';
        t.textContent = btn.textContent;
        btn.innerHTML = '';
        btn.appendChild(t);
        return t;
      })();
    } else {
      btn.classList.remove('loading');
      const spinner = btn.querySelector('.btn-spinner');
      if (spinner) spinner.remove();
    }
  }

  // ---------- 核心 API ----------

  return {

    /**
     * 注册一个知识模块
     * @param {Object} config - 模块配置
     * @param {string} config.name        - 模块唯一标识（如 'quadratic'）
     * @param {string} config.label       - 标签显示文字（如 '二次函数'）
     * @param {string} [config.color]     - 主题色（CSS 颜色值）
     * @param {string} [config.icon]      - 图标 emoji（如 '📐'）
     * @param {string} config.apiEndpoint - 后端 API 端点（如 '/api/quadratic'）
     * @param {Array}  config.inputs      - 输入参数数组
     *   [{ id: string, label: string, defaultValue: string, placeholder: string }]
     * @param {string} [config.calcBtnText] - 计算按钮文字
     * @param {string} [config.calcBtnColor] - 计算按钮颜色
     * @param {Function} [config.buildRequestBody] - 构建请求体 (inputs) => object
     * @param {Function} [config.renderQuickResults] - 自定义核心指标渲染 (data) => html
     * @param {Function} [config.renderSteps] - 自定义步骤渲染 (data) => html
     * @param {string} config.studyContent - 学习内容 HTML
     * @param {string} [config.studyTitle] - 学习区标题
     * @param {string} [config.studyTitleColor] - 学习区标题颜色类
     */
    register(config) {
      if (!config.name || !config.label || !config.apiEndpoint || !config.inputs) {
        console.error('[MathModules] 模块注册失败: 缺少必要参数', config);
        return;
      }

      // 合并默认配置
      const defaultConfig = {
        category: DEFAULT_CATEGORY.name,
        color: '#3182ce',
        icon: '',
        calcBtnText: '计算',
        calcBtnColor: null,
        studyTitle: `📖 ${config.label}深度研讨与中考进阶`,
        studyTitleColor: '',
        buildRequestBody: (inputs) => {
          const body = {};
          inputs.forEach(inp => {
            const el = document.getElementById(`input-${config.name}-${inp.id}`);
            if (config.inputsAsStrings || inp.type === 'matrix' || inp.type === 'vector') {
              body[inp.id] = el.value.trim();
            } else {
              body[inp.id] = parseFraction(el.value);
            }
          });
          return body;
        },
        // 自定义输入验证函数，返回 true/false。若不提供则使用默认的数字验证
        validateInput: null,
        renderQuickResults: defaultRenderQuickResults,
        renderSteps: defaultRenderSteps,
        quickResultsFields: []
      };

      modules[config.name] = { ...defaultConfig, ...config };
      order.push(config.name);
      console.log(`[MathModules] 模块 "${config.label}" 注册成功`);
    },

    /**
     * 注册一个一级学科分类（用于平台化两级标签）
     * @param {Object} config - 学科配置
     * @param {string} config.name  - 学科唯一标识（如 'linear_algebra'）
     * @param {string} config.label - 一级标签显示文字（如 '矩阵与线性代数'）
     * @param {string} [config.icon]  - 图标 emoji
     * @param {string} [config.color] - 学科主题色
     * @param {boolean} [config.placeholder] - 是否占位学科（显示建设中）
     */
    registerCategory(config) {
      if (!config || !config.name || !config.label) {
        console.error('[MathModules] 学科注册失败: 缺少 name 或 label', config);
        return;
      }
      if (categories[config.name]) {
        // 已存在则合并（允许覆盖 label/icon/color）
        Object.assign(categories[config.name], config);
      } else {
        categories[config.name] = { ...config };
        categoryOrder.push(config.name);
      }
      console.log(`[MathModules] 一级学科 "${config.label}" 注册成功`);
    },

    /**
     * 初始化所有已注册模块：生成 DOM、绑定事件
     */
    init() {
      if (order.length === 0) {
        console.warn('[MathModules] 没有已注册的模块');
        return;
      }

      const categoryTabsContainer = document.getElementById('category-tabs');
      const tabsContainer = document.getElementById('module-tabs');
      const panelsContainer = document.getElementById('module-panels');
      const studyContainer = document.getElementById('module-study');

      if (!tabsContainer || !panelsContainer || !studyContainer) {
        console.error('[MathModules] 找不到必要的容器元素');
        return;
      }

      // ---- 0. 确保默认学科存在，并补齐每个模块的归属 ----
      if (!categories[DEFAULT_CATEGORY.name]) {
        categories[DEFAULT_CATEGORY.name] = { ...DEFAULT_CATEGORY };
        categoryOrder.unshift(DEFAULT_CATEGORY.name);
      }
      order.forEach(name => {
        const mod = modules[name];
        const catName = mod.category || DEFAULT_CATEGORY.name;
        mod.category = catName;
        if (!categories[catName]) {
          categories[catName] = { name: catName, label: catName, icon: '', color: '#3182ce' };
          categoryOrder.push(catName);
        }
      });

      // ---- 1. 渲染一级学科标签栏 ----
      if (categoryTabsContainer) categoryTabsContainer.innerHTML = '';
      tabsContainer.innerHTML = '';
      panelsContainer.innerHTML = '';
      studyContainer.innerHTML = '';

      categoryOrder.forEach(catName => {
        const cat = categories[catName];
        const cbtn = document.createElement('button');
        cbtn.className = 'category-btn';
        cbtn.dataset.category = catName;
        cbtn.innerHTML = `<span class="category-icon">${cat.icon}</span><span class="category-label">${cat.label}</span>`;
        cbtn.onclick = () => this.switchCategory(catName);
        categoryTabsContainer.appendChild(cbtn);
      });

      // ---- 2. 遍历所有注册模块，生成二级标签、面板与学习区 ----
      order.forEach((name) => {
        const mod = modules[name];
        const catName = mod.category;

        // 二级标签按钮
        const btn = document.createElement('button');
        btn.className = 'tab-btn';
        btn.textContent = `${mod.icon} ${mod.label}`.trim();
        btn.dataset.module = name;
        btn.dataset.category = catName;
        btn.onclick = () => this.switchModule(name);
        tabsContainer.appendChild(btn);

        // 输入面板
        const panel = document.createElement('div');
        panel.id = `panel-${name}`;
        panel.className = 'panel';
        panel.dataset.category = catName;

        const inputGroup = document.createElement('div');
        inputGroup.className = 'input-group';

        mod.inputs.forEach(inp => {
          const item = document.createElement('div');
          item.className = 'input-item';
          
          const label = document.createElement('label');
          label.htmlFor = `input-${name}-${inp.id}`;
          label.textContent = inp.label;
          
          const inputWrapper = document.createElement('div');
          inputWrapper.style.cssText = 'display:flex; flex-direction:column; flex:1;';

          // 如果是 select 类型，创建下拉选择框
          if (inp.type === 'select' && inp.options) {
            const select = document.createElement('select');
            select.id = `input-${name}-${inp.id}`;
            select.className = 'input-select';

            inp.options.forEach(opt => {
              const option = document.createElement('option');
              option.value = opt.value;
              option.textContent = opt.label || opt.value;
              if (opt.value === (inp.defaultValue || inp.options[0].value)) {
                option.selected = true;
              }
              select.appendChild(option);
            });

            // 切换选项时自动计算
            select.addEventListener('change', () => {
              InputValidator._clearState(select);
              InputValidator.validateInput(select, name);
            });

            inputWrapper.appendChild(select);
          } else if (inp.type === 'matrix') {
            // 矩阵多行文本域输入（每行一个矩阵行，元素用空格或逗号分隔）
            const ta = document.createElement('textarea');
            ta.id = `input-${name}-${inp.id}`;
            ta.className = 'matrix-textarea';
            ta.rows = inp.rows || 4;
            ta.value = inp.defaultValue || '';
            ta.placeholder = inp.placeholder || '每行一个矩阵行，元素用空格或逗号分隔';
            ta.spellcheck = false;

            ta.addEventListener('input', () => {
              InputValidator._clearState(ta);
            });
            ta.addEventListener('blur', () => {
              InputValidator.validateInput(ta, name);
            });

            inputWrapper.appendChild(ta);
          } else {
            // 普通文本框输入
            const input = document.createElement('input');
            input.type = 'text';
            input.id = `input-${name}-${inp.id}`;
            input.value = inp.defaultValue || '';
            input.placeholder = inp.placeholder || '';

            // ✨ 键盘 Enter 提交计算
            input.addEventListener('keydown', (e) => {
              if (e.key === 'Enter') {
                e.preventDefault();
                this.calculate(name);
              }
            });

            // ✨ 输入时清除验证状态
            input.addEventListener('input', () => {
              InputValidator._clearState(input);
            });

            // ✨ 移出焦点时验证
            input.addEventListener('blur', () => {
              InputValidator.validateInput(input, name);
            });

            inputWrapper.appendChild(input);
          }

          // 如果有 hint 提示文字，在输入框下方显示
          if (inp.hint) {
            const hint = document.createElement('small');
            hint.className = 'input-hint';
            hint.textContent = inp.hint;
            inputWrapper.appendChild(hint);
          }
          
          item.appendChild(label);
          item.appendChild(inputWrapper);
          inputGroup.appendChild(item);
        });

        const calcBtn = document.createElement('button');
        calcBtn.className = 'calc-btn';
        calcBtn.innerHTML = `<span class="btn-text">${mod.calcBtnText}</span>`;
        if (mod.calcBtnColor) {
          calcBtn.style.backgroundColor = mod.calcBtnColor;
        }
        calcBtn.onclick = () => this.calculate(name);
        inputGroup.appendChild(calcBtn);

        panel.appendChild(inputGroup);
        panelsContainer.appendChild(panel);

        // 学习内容区域
        const studySection = document.createElement('div');
        studySection.id = `study-${name}`;
        studySection.className = 'study-section';
        studySection.dataset.category = catName;
        studySection.innerHTML = mod.studyContent || '';
        studyContainer.appendChild(studySection);
      });

      // ---- 3. 初始化暗色模式 ----
      DarkMode.init();

      // ---- 4. 恢复上次选中的学科并激活 ----
      let targetCat = categoryOrder[0];
      try {
        const savedCat = localStorage.getItem('math_helper_active_category');
        if (savedCat && categories[savedCat]) targetCat = savedCat;
      } catch (e) { /* localStorage 不可用时忽略 */ }
      this.switchCategory(targetCat);

      console.log('[MathModules] 初始化完成，已加载', order.length, '个模块、', categoryOrder.length, '个一级学科');
    },

    /**
     * 切换模块
     * @param {string} name - 模块名
     */
    switchModule(name) {
      if (!modules[name]) {
        console.error(`[MathModules] 模块 "${name}" 不存在`);
        return;
      }

      currentModule = name;
      activeCategory = modules[name].category;

      // 同步一级学科标签
      document.querySelectorAll('.category-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.category === activeCategory);
      });

      // 切换二级标签（仅显示当前学科，激活当前模块）
      document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.style.display = btn.dataset.category === activeCategory ? '' : 'none';
        btn.classList.toggle('active', btn.dataset.module === name);
      });

      // 切换面板与学习区
      order.forEach(modName => {
        const panel = document.getElementById(`panel-${modName}`);
        if (panel) panel.classList.toggle('active', modName === name);

        const study = document.getElementById(`study-${modName}`);
        if (study) study.style.display = modName === name ? 'block' : 'none';
      });

      // 清除验证状态
      InputValidator.clearAll(name);

      // 自动计算
      this.calculate(name);
      setTimeout(triggerMathJax, 100);
    },

    /**
     * 切换一级学科
     * @param {string} name - 学科名
     */
    switchCategory(name) {
      if (!categories[name]) {
        console.error(`[MathModules] 学科 "${name}" 不存在`);
        return;
      }

      activeCategory = name;
      try { localStorage.setItem('math_helper_active_category', name); } catch (e) {}

      // 切换一级标签 active
      document.querySelectorAll('.category-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.category === name);
      });

      // 该学科下的模块
      const modsOfCat = order.filter(m => modules[m].category === name);

      // 切换二级标签显示
      document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.style.display = btn.dataset.category === name ? '' : 'none';
        if (btn.dataset.category !== name) btn.classList.remove('active');
      });

      if (modsOfCat.length > 0) {
        this.switchModule(modsOfCat[0]);
      } else {
        // 占位学科（如「微积分」）— 显示建设中提示
        currentModule = null;
        order.forEach(modName => {
          const panel = document.getElementById(`panel-${modName}`);
          if (panel) panel.classList.remove('active');
          const study = document.getElementById(`study-${modName}`);
          if (study) study.style.display = 'none';
        });
        const plotContainer = document.getElementById('plot-container');
        if (plotContainer) plotContainer.innerHTML = '<p class="placeholder-text">🚧 该学科内容建设中，敬请期待…</p>';
        const quickRes = document.getElementById('quick-results');
        if (quickRes) quickRes.innerHTML = '<p class="placeholder-text">等待计算...</p>';
        const stepsBox = document.getElementById('steps-res');
        if (stepsBox) stepsBox.innerHTML = '<p class="placeholder-text">请输入参数...</p>';
      }
    },

    /**
     * 调用 API 执行计算
     * @param {string} name - 模块名
     */
    calculate(name) {
      const mod = modules[name];
      if (!mod) return;

      // 防止连续点击
      if (isCalculating) return;

      // 验证输入
      if (!InputValidator.validateAll(name)) {
        Notifications.warning('请输入有效的数值后再计算');
        return;
      }

      isCalculating = true;
      setCalcButtonLoading(name, true);

      // 显示加载状态
      const plotContainer = document.getElementById('plot-container');
      if (plotContainer) {
        plotContainer.classList.add('loading');
      }

      // 构建请求体
      const body = mod.buildRequestBody(mod.inputs);
      
      // 校验：检查是否有 NaN
      const hasNaN = Object.values(body).some(v => v === null || v === undefined || (typeof v === 'number' && isNaN(v)));
      if (hasNaN) {
        isCalculating = false;
        setCalcButtonLoading(name, false);
        if (plotContainer) plotContainer.classList.remove('loading');
        Notifications.error('输入中包含无效数值，请检查后重试');
        return;
      }

      fetch(mod.apiEndpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body)
      })
      .then(async (res) => {
        // 后端错误统一走 HTTPException → {"detail": ...}；成功才是业务数据。
        // 在这里归一成 { error }，下游 render() 只认 data.error。
        let data = {};
        try {
          data = await res.json();
        } catch (e) {
          data = {};
        }
        if (!res.ok) {
          let detail = data && data.detail;
          if (Array.isArray(detail)) {
            // FastAPI 422 校验错误：[{loc, msg, type}, ...]
            detail = detail.map(d => (d && d.msg) || JSON.stringify(d)).join('；');
          } else if (detail && typeof detail === 'object') {
            detail = JSON.stringify(detail);
          }
          return { error: detail || `请求失败（HTTP ${res.status}）` };
        }
        return data;
      })
      .then(data => {
        this.render(data, name);
        if (data.error) {
          Notifications.error(data.error);
        } else {
          Notifications.success('计算完成 ✓');
        }
      })
      .catch(err => {
        console.error(`[MathModules] ${name} 请求失败:`, err);
        Notifications.error('网络请求失败，请确保后端服务正在运行');
      })
      .finally(() => {
        isCalculating = false;
        setCalcButtonLoading(name, false);
        if (plotContainer) plotContainer.classList.remove('loading');
      });
    },

    /**
     * 渲染计算结果
     * @param {Object} data - 后端返回的数据
     * @param {string} name - 模块名
     */
    render(data, name) {
      const mod = modules[name];
      if (!mod) return;

      if (data.error) {
        // 后端返回的错误会通过通知系统显示 + 在步骤区显示
        document.getElementById('plot-container').innerHTML = '<p class="placeholder-text" style="color: var(--error-color);">计算出现错误</p>';
        const quickRes = document.getElementById('quick-results');
        if (quickRes) {
          quickRes.innerHTML = `<p style="color: var(--error-color);">${data.error}</p>`;
        }
        const stepsBox = document.getElementById('steps-res');
        if (stepsBox) {
          stepsBox.innerHTML = `<p style="color: var(--error-color);">${data.error}</p>`;
        }
        return;
      }

      // 渲染主结果区：优先 SVG 图像，其次矩阵结果，最后占位
      if (data.plot_svg) {
        document.getElementById('plot-container').innerHTML = data.plot_svg;
        setTimeout(setupInteractiveZoom, 50);
      } else if (data.matrix) {
        document.getElementById('plot-container').innerHTML =
          '<div class="matrix-result-wrap">' + matrixToHTML(data.matrix) + '</div>';
      } else if (data.result_text) {
        const safe = String(data.result_text)
          .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
        document.getElementById('plot-container').innerHTML =
          `<div class="result-text-wrap" style="font-size:1.5em;padding:1.2em;text-align:center;word-break:break-word;white-space:pre-wrap;line-height:1.7;">${safe}</div>`;
      } else {
        document.getElementById('plot-container').innerHTML = '<p class="placeholder-text">暂无图像数据</p>';
      }

      // 渲染核心指标
      const quickRes = document.getElementById('quick-results');
      if (quickRes) {
        const quickHtml = mod.renderQuickResults(data, mod);
        quickRes.innerHTML = quickHtml || '<p class="placeholder-text">等待计算...</p>';
      }

      // 渲染演绎步骤
      const stepsBox = document.getElementById('steps-res');
      if (stepsBox) {
        const stepsHtml = mod.renderSteps(data, mod);
        stepsBox.innerHTML = stepsHtml || '<p class="placeholder-text">请输入参数...</p>';
      }

      setTimeout(triggerMathJax, 100);
    },

    /**
     * 手动获取当前模块名
     */
    getCurrent() {
      return currentModule;
    },

    /**
     * 获取已注册的模块列表
     */
    getModules() {
      return order.map(name => ({ name, ...modules[name] }));
    },

    /**
     * 获取已注册的一级学科列表
     */
    getCategories() {
      return categoryOrder.map(name => ({ name, ...categories[name] }));
    },

    /**
     * 获取当前激活的学科名
     */
    getActiveCategory() {
      return activeCategory;
    },

    /**
     * 将二维数组矩阵渲染为 HTML 表格（供矩阵模块使用）
     */
    formatMatrix(matrix) {
      return matrixToHTML(matrix);
    },

    /**
     * 解析分数输入（支持 "3/4"、"0.5"），供自定义 buildRequestBody 复用
     */
    parseFraction,

    /**
     * 获取通知系统引用（供外部调用）
     */
    getNotifications() {
      return Notifications;
    }
  };

})();

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', function() {
  // 给模块加载一点时间（脚本在 app.js 之后加载）
  setTimeout(() => MathModules.init(), 50);
});