#!/usr/bin/env bash
# scripts/verify.sh — math_helper 验证资产（协作规范 v2 §3.8）
#
# 用法：
#   bash scripts/verify.sh                              # 服务默认在 127.0.0.1:8001
#   BASE=http://192.168.4.109:8001 bash scripts/verify.sh
#
# 前置：服务已在 $BASE 跑起（本脚本不负责起服务）。
# 退出码：0 全过；1 有用例失败；2 服务不可达。
set -uo pipefail

cd "$(dirname "$0")/.."
BASE=${BASE:-http://127.0.0.1:8001}
FAIL=0

ok()  { printf '  \033[32mOK\033[0m   %s\n' "$1"; }
bad() { printf '  \033[31mFAIL\033[0m %s\n' "$1"; FAIL=1; }

# post <name> <path> <json> <期望状态码> <响应必须包含的字面量>
post() {
  local name=$1 path=$2 body=$3 want=$4 needle=$5 out code
  out=$(mktemp)
  code=$(curl -s -m 120 -o "$out" -w '%{http_code}' -X POST "$BASE$path" \
         -H 'Content-Type: application/json' -d "$body" || echo 000)
  if [ "$code" != "$want" ]; then
    bad "$name：期望 HTTP $want，得到 $code"; rm -f "$out"; return
  fi
  if ! grep -qF -- "$needle" "$out"; then
    bad "$name：响应里找不到「$needle」"; rm -f "$out"; return
  fi
  ok "$name → $code"
  rm -f "$out"
}

# get_ok <name> <path> <响应必须包含的字面量>
get_ok() {
  local name=$1 path=$2 needle=$3 out code
  out=$(mktemp)
  code=$(curl -s -m 30 -o "$out" -w '%{http_code}' "$BASE$path" || echo 000)
  if [ "$code" != "200" ]; then bad "$name：期望 200，得到 $code"; rm -f "$out"; return; fi
  if ! grep -qF -- "$needle" "$out"; then bad "$name：内容里找不到「$needle」"; rm -f "$out"; return; fi
  ok "$name → 200"
  rm -f "$out"
}

echo "== [1/4] 模块级断言（不需要服务） =="
if .venv/bin/python scripts/verify_module.py > /tmp/verify_module.out 2>&1; then
  ok "verify_module.py 全过（$(grep -c '^  OK' /tmp/verify_module.out) 项）"
else
  bad "verify_module.py 失败"; sed -n '/FAIL/p' /tmp/verify_module.out | head -20
fi

echo "== [2/4] 服务可达性 $BASE =="
if ! curl -sf -m 5 "$BASE/health" > /dev/null; then
  echo "  服务不可达，先起服务再跑本脚本："
  echo "  cd ~/project/math_helper && (setsid .venv/bin/uvicorn backend.main:app \\"
  echo "    --host 0.0.0.0 --port 8001 > ~/.local/state/math_helper/uvicorn.log 2>&1 < /dev/null &)"
  exit 2
fi
ok "/health 200"

echo "== [3/4] 静态资源与已修缺陷的回归锚点 =="
css=$(curl -s -m 30 "$BASE/static/css/main.css")
if [ -z "$css" ]; then
  bad "main.css 取不到"
else
  o=$(printf '%s' "$css" | tr -cd '{' | wc -c)
  c=$(printf '%s' "$css" | tr -cd '}' | wc -c)
  [ "$o" = "$c" ] && ok "main.css 括号配平 $o/$c" || bad "main.css 括号不配平 $o/$c"
  printf '%s' "$css" | grep -qF '.category-tabs' && ok "main.css 含一级标签栏规则" || bad "main.css 缺 .category-tabs"
fi
js=$(curl -s -m 30 "$BASE/static/js/app.js")
printf '%s' "$js" | grep -qF 'res.ok' && ok "app.js 含 res.ok 错误分支（P0-2）" || bad "app.js 缺 res.ok 分支"
get_ok "首页 /" "/" "个人数学学习工具"

echo "== [4/4] HTTP 契约 =="
# 正常路径（六模块 + 线代）
post "circle 负圆心"          /api/circle        '{"x0":-2,"y0":-3,"r":2}'          200 '(x + 2)²'
post "circle 无实数交点"      /api/circle        '{"x0":0,"y0":5,"r":1}'            200 '无交点'
post "quadratic"             /api/quadratic     '{"a":2,"b":3,"c":-5}'             200 'plot_svg'
post "inverse"               /api/inverse       '{"k":-2}'                        200 'quadrant'
post "trigonometric"         /api/trigonometric '{"func":"sin","A":2,"omega":3,"phi":1}' 200 'period'
post "exponential"           /api/exponential   '{"a":2,"b":3}'                    200 'base'
post "projection"            /api/projection    '{"shape":"cube"}'                 200 'view_top'
post "la matrix_add"         /api/la/matrix_add '{"A":"1,2;3,4","B":"5,6;7,8"}'    200 'matrix'
# 错误路径（P0-2 契约）
post "circle r=-1"     /api/circle        '{"x0":0,"y0":0,"r":-1}'           400 'detail'
post "circle 缺字段"   /api/circle        '{}'                               422 'detail'
post "quadratic a=0"   /api/quadratic     '{"a":0,"b":1,"c":1}'              400 'detail'
post "projection 未知类型" /api/projection '{"shape":"nope"}'                400 'detail'

echo
if [ "$FAIL" = "0" ]; then echo "ALL PASS"; else echo "FAILED（见上）"; fi
exit "$FAIL"
