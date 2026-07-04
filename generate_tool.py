#!/usr/bin/env python3
"""生成中际旭创 交互式技术指标调节 HTML 工具 (使用前复权数据)"""

import json, csv, os

# 1) 读CSV日线
csv_path = os.path.join(os.path.dirname(__file__), "..", "output", "300308_中际旭创_日线.csv")
daily = []
with open(csv_path, encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        daily.append({
            "date": row["trade_date"],
            "open": float(row["open"]),
            "high": float(row["high"]),
            "low": float(row["low"]),
            "close": float(row["close"]),
            "vol": float(row["vol"]),
        })
daily.reverse()  # 升序

# 2) 读复权因子 (从 Tushare 获取)
adj_raw = [
    {"date":"20250704","adj":6.5893},{"date":"20250707","adj":6.5893},{"date":"20250708","adj":6.5893},
    {"date":"20250709","adj":6.5893},{"date":"20250710","adj":6.5893},{"date":"20250711","adj":6.5893},
    {"date":"20250714","adj":6.5893},{"date":"20250715","adj":6.5893},{"date":"20250716","adj":6.5893},
    {"date":"20250717","adj":6.5893},{"date":"20250718","adj":6.5893},{"date":"20250721","adj":6.5893},
    {"date":"20250722","adj":6.5893},{"date":"20250723","adj":6.5893},{"date":"20250724","adj":6.5893},
    {"date":"20250725","adj":6.5893},{"date":"20250728","adj":6.5893},{"date":"20250729","adj":6.5893},
    {"date":"20250730","adj":6.5893},{"date":"20250731","adj":6.5893},{"date":"20250801","adj":6.5893},
    {"date":"20250804","adj":6.5893},{"date":"20250805","adj":6.5893},{"date":"20250806","adj":6.5893},
    {"date":"20250807","adj":6.5893},{"date":"20250808","adj":6.5893},{"date":"20250811","adj":6.5893},
    {"date":"20250812","adj":6.5893},{"date":"20250813","adj":6.5893},{"date":"20250814","adj":6.5893},
    {"date":"20250815","adj":6.5893},{"date":"20250818","adj":6.5893},{"date":"20250819","adj":6.5893},
    {"date":"20250820","adj":6.5893},{"date":"20250821","adj":6.5893},{"date":"20250822","adj":6.5893},
    {"date":"20250825","adj":6.5893},{"date":"20250826","adj":6.5893},{"date":"20250827","adj":6.5893},
    {"date":"20250828","adj":6.5893},{"date":"20250829","adj":6.5893},{"date":"20250901","adj":6.5893},
    {"date":"20250902","adj":6.5893},{"date":"20250903","adj":6.5893},{"date":"20250904","adj":6.5893},
    {"date":"20250905","adj":6.5893},{"date":"20250908","adj":6.5893},{"date":"20250909","adj":6.5893},
    {"date":"20250910","adj":6.5893},{"date":"20250911","adj":6.5893},{"date":"20250912","adj":6.5893},
    {"date":"20250915","adj":6.5893},{"date":"20250916","adj":6.5893},{"date":"20250917","adj":6.5893},
    {"date":"20250918","adj":6.5893},{"date":"20250919","adj":6.5893},{"date":"20250922","adj":6.5893},
    {"date":"20250923","adj":6.5893},{"date":"20250924","adj":6.5893},{"date":"20250925","adj":6.5893},
    {"date":"20250926","adj":6.5893},{"date":"20250929","adj":6.5893},{"date":"20250930","adj":6.5893},
    {"date":"20251009","adj":6.5893},{"date":"20251010","adj":6.5893},{"date":"20251013","adj":6.5961},
    {"date":"20251014","adj":6.5961},{"date":"20251015","adj":6.5961},{"date":"20251016","adj":6.5961},
    {"date":"20251017","adj":6.5961},{"date":"20251020","adj":6.5961},{"date":"20251021","adj":6.5961},
    {"date":"20251022","adj":6.5961},{"date":"20251023","adj":6.5961},{"date":"20251024","adj":6.5961},
    {"date":"20251027","adj":6.5961},{"date":"20251028","adj":6.5961},{"date":"20251029","adj":6.5961},
    {"date":"20251030","adj":6.5961},{"date":"20251031","adj":6.5961},{"date":"20251103","adj":6.5961},
    {"date":"20251104","adj":6.5961},{"date":"20251105","adj":6.5961},{"date":"20251106","adj":6.5961},
    {"date":"20251107","adj":6.5961},{"date":"20251110","adj":6.5961},{"date":"20251111","adj":6.5961},
    {"date":"20251112","adj":6.5961},{"date":"20251113","adj":6.5961},{"date":"20251114","adj":6.5961},
    {"date":"20251117","adj":6.5961},{"date":"20251118","adj":6.5961},{"date":"20251119","adj":6.5961},
    {"date":"20251120","adj":6.5961},{"date":"20251121","adj":6.5961},{"date":"20251124","adj":6.5961},
    {"date":"20251125","adj":6.5961},{"date":"20251126","adj":6.5961},{"date":"20251127","adj":6.5961},
    {"date":"20251128","adj":6.5961},{"date":"20251201","adj":6.5961},{"date":"20251202","adj":6.5961},
    {"date":"20251203","adj":6.5961},{"date":"20251204","adj":6.5961},{"date":"20251205","adj":6.5961},
    {"date":"20251208","adj":6.5961},{"date":"20251209","adj":6.5961},{"date":"20251210","adj":6.5961},
    {"date":"20251211","adj":6.5961},{"date":"20251212","adj":6.5961},{"date":"20251215","adj":6.5961},
    {"date":"20251216","adj":6.5961},{"date":"20251217","adj":6.5961},{"date":"20251218","adj":6.5961},
    {"date":"20251219","adj":6.5961},{"date":"20251222","adj":6.5961},{"date":"20251223","adj":6.5961},
    {"date":"20251224","adj":6.5961},{"date":"20251225","adj":6.5961},{"date":"20251226","adj":6.5961},
    {"date":"20251229","adj":6.5961},{"date":"20251230","adj":6.5961},{"date":"20251231","adj":6.5961},
    {"date":"20260105","adj":6.5961},{"date":"20260106","adj":6.5961},{"date":"20260107","adj":6.5961},
    {"date":"20260108","adj":6.5961},{"date":"20260109","adj":6.5961},{"date":"20260112","adj":6.5961},
    {"date":"20260113","adj":6.5961},{"date":"20260114","adj":6.5961},{"date":"20260115","adj":6.5961},
    {"date":"20260116","adj":6.5961},{"date":"20260119","adj":6.5961},{"date":"20260120","adj":6.5961},
    {"date":"20260121","adj":6.5961},{"date":"20260122","adj":6.5961},{"date":"20260123","adj":6.5961},
    {"date":"20260126","adj":6.5961},{"date":"20260127","adj":6.5961},{"date":"20260128","adj":6.5961},
    {"date":"20260129","adj":6.5961},{"date":"20260130","adj":6.5961},{"date":"20260202","adj":6.5961},
    {"date":"20260203","adj":6.5961},{"date":"20260204","adj":6.5961},{"date":"20260205","adj":6.5961},
    {"date":"20260206","adj":6.5961},{"date":"20260209","adj":6.5961},{"date":"20260210","adj":6.5961},
    {"date":"20260211","adj":6.5961},{"date":"20260212","adj":6.5961},{"date":"20260213","adj":6.5961},
    {"date":"20260224","adj":6.5961},{"date":"20260225","adj":6.5961},{"date":"20260226","adj":6.5961},
    {"date":"20260227","adj":6.5961},{"date":"20260302","adj":6.5961},{"date":"20260303","adj":6.5961},
    {"date":"20260304","adj":6.5961},{"date":"20260305","adj":6.5961},{"date":"20260306","adj":6.5961},
    {"date":"20260309","adj":6.5961},{"date":"20260310","adj":6.5961},{"date":"20260311","adj":6.5961},
    {"date":"20260312","adj":6.5961},{"date":"20260313","adj":6.5961},{"date":"20260316","adj":6.5961},
    {"date":"20260317","adj":6.5961},{"date":"20260318","adj":6.5961},{"date":"20260319","adj":6.5961},
    {"date":"20260320","adj":6.5961},{"date":"20260323","adj":6.5961},{"date":"20260324","adj":6.5961},
    {"date":"20260325","adj":6.5961},{"date":"20260326","adj":6.5961},{"date":"20260327","adj":6.5961},
    {"date":"20260330","adj":6.5961},{"date":"20260331","adj":6.5961},{"date":"20260401","adj":6.5961},
    {"date":"20260402","adj":6.5961},{"date":"20260403","adj":6.5961},{"date":"20260407","adj":6.5961},
    {"date":"20260408","adj":6.5961},{"date":"20260409","adj":6.5961},{"date":"20260410","adj":6.5961},
    {"date":"20260413","adj":6.5961},{"date":"20260414","adj":6.5961},{"date":"20260415","adj":6.5961},
    {"date":"20260416","adj":6.5961},{"date":"20260417","adj":6.5961},{"date":"20260420","adj":6.5961},
    {"date":"20260421","adj":6.5961},{"date":"20260422","adj":6.5961},{"date":"20260423","adj":6.5961},
    {"date":"20260424","adj":6.5961},{"date":"20260427","adj":6.5961},{"date":"20260428","adj":6.5961},
    {"date":"20260429","adj":6.5961},{"date":"20260430","adj":6.6039},{"date":"20260506","adj":6.6039},
    {"date":"20260507","adj":6.6039},{"date":"20260508","adj":6.6039},{"date":"20260511","adj":6.6039},
    {"date":"20260512","adj":6.6039},{"date":"20260513","adj":6.6039},{"date":"20260514","adj":6.6039},
    {"date":"20260515","adj":6.6039},{"date":"20260518","adj":6.6039},{"date":"20260519","adj":6.6039},
    {"date":"20260520","adj":6.6039},{"date":"20260521","adj":6.6039},{"date":"20260522","adj":6.6039},
    {"date":"20260525","adj":6.6039},{"date":"20260526","adj":6.6039},{"date":"20260527","adj":6.6039},
    {"date":"20260528","adj":6.6039},{"date":"20260529","adj":6.6039},{"date":"20260601","adj":6.6039},
    {"date":"20260602","adj":6.6039},{"date":"20260603","adj":6.6039},{"date":"20260604","adj":6.6039},
    {"date":"20260605","adj":6.6039},{"date":"20260608","adj":6.6039},{"date":"20260609","adj":6.6039},
    {"date":"20260610","adj":6.6039},{"date":"20260611","adj":6.6039},{"date":"20260612","adj":6.6039},
    {"date":"20260615","adj":6.6039},{"date":"20260616","adj":6.6039},{"date":"20260617","adj":6.6039},
    {"date":"20260618","adj":6.6039},{"date":"20260622","adj":6.6039},{"date":"20260623","adj":6.6039},
    {"date":"20260624","adj":6.6039},{"date":"20260625","adj":6.6039},{"date":"20260626","adj":6.6039},
    {"date":"20260629","adj":6.6039},{"date":"20260630","adj":6.6039},{"date":"20260701","adj":6.6039},
    {"date":"20260702","adj":6.6039},{"date":"20260703","adj":6.6039},
]
adj_map = {a["date"]: a["adj"] for a in adj_raw}
latest_adj = adj_raw[-1]["adj"]  # 6.6039

# 3) 计算前复权价格
data_js = []
for d in daily:
    date_str = d["date"]
    f = adj_map.get(date_str, latest_adj)
    ratio = f / latest_adj  # 前复权因子
    data_js.append([
        f"{date_str[:4]}-{date_str[4:6]}-{date_str[6:]}",
        round(d["open"] * ratio, 2),
        round(d["high"] * ratio, 2),
        round(d["low"] * ratio, 2),
        round(d["close"] * ratio, 2),
        round(d["vol"] / 100, 2),  # 手 → 百手 (更易读)
    ])

data_json = json.dumps(data_js, ensure_ascii=False)

# 4) 生成 HTML
html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>中际旭创 300308.SZ — 交互式技术指标工具</title>
<script src="https://cdn.jsdelivr.net/npm/echarts@5.5.0/dist/echarts.min.js"></script>
<style>
:root{{--bg:#1a1a2e;--card:#16213e;--text:#e0e0e0;--sub:#8892b0;--red:#e74c3c;--green:#27ae60;--accent:#64ffda;--border:#233554;--input-bg:#0a192f}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:var(--bg);color:var(--text);min-height:100vh;overflow-x:hidden}}
.header{{background:linear-gradient(135deg,#0a192f,#112240);padding:16px 24px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--border);flex-wrap:wrap;gap:12px}}
.header h1{{font-size:18px;color:var(--accent)}}
.header .info{{font-size:12px;color:var(--sub)}}
.header .badge{{background:var(--accent);color:#0a192f;padding:2px 8px;border-radius:4px;font-size:11px;font-weight:600;margin-left:8px}}
.layout{{display:flex;height:calc(100vh - 57px)}}
.sidebar{{width:280px;min-width:280px;background:var(--card);border-right:1px solid var(--border);overflow-y:auto;padding:16px}}
.sidebar h3{{font-size:13px;color:var(--accent);margin-bottom:12px;letter-spacing:1px;text-transform:uppercase}}
.panel{{margin-bottom:18px;padding:12px;background:rgba(10,25,47,0.5);border-radius:8px;border:1px solid var(--border)}}
.panel label{{display:flex;justify-content:space-between;align-items:center;font-size:12px;color:var(--sub);margin-bottom:4px}}
.panel label .val{{color:var(--accent);font-weight:600;font-size:13px}}
.panel input[type=range]{{-webkit-appearance:none;width:100%;height:4px;background:var(--border);border-radius:4px;outline:none;margin:6px 0}}
.panel input[type=range]::-webkit-slider-thumb{{-webkit-appearance:none;width:18px;height:18px;background:var(--accent);border-radius:50%;cursor:pointer;border:2px solid #0a192f}}
.panel input[type=range]::-webkit-slider-thumb:hover{{transform:scale(1.1)}}
.panel select{{width:100%;padding:4px 8px;background:var(--input-bg);color:var(--text);border:1px solid var(--border);border-radius:4px;font-size:12px;margin-top:4px}}
.btn{{width:100%;padding:10px;background:var(--accent);color:#0a192f;border:none;border-radius:6px;font-weight:600;cursor:pointer;font-size:13px;transition:all .2s;margin-top:8px}}
.btn:hover{{opacity:0.85}}
.btn.reset{{background:transparent;border:1px solid var(--border);color:var(--sub);margin-top:4px}}
.charts-area{{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:4px;padding:4px;overflow:hidden}}
.chart-box{{background:var(--card);border-radius:6px;position:relative}}
.chart-box.full{{grid-column:1/-1}}
.footer{{text-align:center;padding:8px;font-size:11px;color:var(--sub);background:var(--card);border-top:1px solid var(--border)}}
.pop{{position:absolute;top:8px;right:8px;font-size:10px;color:var(--accent);background:rgba(100,255,218,0.1);padding:2px 6px;border-radius:4px;z-index:10}}
</style>
</head>
<body>

<div class="header">
  <div>
    <h1>中际旭创 <span style="font-size:13px;font-weight:400;color:var(--sub);">300308.SZ · 前复权</span><span class="badge">LIVE</span></h1>
    <div class="info">数据区间: 2025-07-04 ~ 2026-07-03 · 242 交易日 · 数据来源: Tushare Pro</div>
  </div>
</div>

<div class="layout">
  <div class="sidebar">
    <h3>参数控制台</h3>

    <div class="panel">
      <label>RSI 周期 <span class="val" id="rsi-val">14</span></label>
      <input type="range" id="rsi-per" min="2" max="50" value="14" oninput="updateVal('rsi')">
    </div>

    <div class="panel">
      <label>MACD 快线 <span class="val" id="macd-fast-val">12</span></label>
      <input type="range" id="macd-fast" min="2" max="50" value="12" oninput="updateVal('macd-fast')">
      <label>MACD 慢线 <span class="val" id="macd-slow-val">26</span></label>
      <input type="range" id="macd-slow" min="5" max="100" value="26" oninput="updateVal('macd-slow')">
      <label>MACD 信号 <span class="val" id="macd-sig-val">9</span></label>
      <input type="range" id="macd-sig" min="2" max="30" value="9" oninput="updateVal('macd-sig')">
    </div>

    <div class="panel">
      <label>布林带周期 <span class="val" id="bb-per-val">20</span></label>
      <input type="range" id="bb-per" min="5" max="60" value="20" oninput="updateVal('bb-per')">
      <label>布林带标准差 <span class="val" id="bb-std-val">2.0</span></label>
      <input type="range" id="bb-std" min="0.5" max="4.0" step="0.1" value="2.0" oninput="updateVal('bb-std')">
    </div>

    <div class="panel">
      <label>ATR 周期 <span class="val" id="atr-per-val">14</span></label>
      <input type="range" id="atr-per" min="2" max="50" value="14" oninput="updateVal('atr-per')">
    </div>

    <button class="btn" onclick="redrawAll()">应用参数 & 重绘</button>
    <button class="btn reset" onclick="resetParams()">恢复默认参数</button>

    <div style="margin-top:16px;font-size:11px;color:var(--sub);text-align:center;">
      拖动滑块 → 点"应用参数"<br>即时重绘所有图表
    </div>
  </div>

  <div class="charts-area">
    <div class="chart-box" id="chart-bb"><div class="pop">布林带</div></div>
    <div class="chart-box" id="chart-rsi"><div class="pop">RSI</div></div>
    <div class="chart-box" id="chart-macd"><div class="pop">MACD</div></div>
    <div class="chart-box" id="chart-atr"><div class="pop">ATR</div></div>
  </div>
</div>
<div class="footer">前复权数据 · 技术指标实时计算 · 不构成投资建议</div>

<script>
// ===== 嵌入式数据 =====
var RAW = {data_json};

// 提取各序列
var dates = [], O = [], H = [], L = [], C = [], V = [];
RAW.forEach(function(r){{ dates.push(r[0]); O.push(r[1]); H.push(r[2]); L.push(r[3]); C.push(r[4]); V.push(r[5]); }})

// 常量
var UP = '#e74c3c', DN = '#27ae60';

// ===== 技术指标计算 (JS原生) =====
function ema(data, n) {{
  var k = 2/(n+1), out = new Array(data.length);
  out[0] = data[0];
  for (var i = 1; i < data.length; i++) out[i] = data[i]*k + out[i-1]*(1-k);
  return out;
}}

function sma(data, n) {{
  var out = new Array(data.length);
  for (var i = 0; i < data.length; i++) {{
    if (i < n-1) out[i] = null;
    else {{ var sum = 0; for (var j = i-n+1; j <= i; j++) sum += data[j]; out[i] = sum/n; }}
  }}
  return out;
}}

function wilderSmooth(data, n) {{
  var out = new Array(data.length);
  for (var i = 0; i < data.length; i++) {{
    if (i < n) out[i] = null;
    else if (i === n) {{ var sum = 0; for (var j = 1; j <= n; j++) sum += data[j]; out[i] = sum/n; }}
    else out[i] = (out[i-1]*(n-1) + data[i]) / n;
  }}
  return out;
}}

function computeRSI(close, n) {{
  var gain = new Array(close.length).fill(0), loss = new Array(close.length).fill(0);
  for (var i = 1; i < close.length; i++) {{
    var d = close[i]-close[i-1];
    gain[i] = d > 0 ? d : 0; loss[i] = d < 0 ? -d : 0;
  }}
  var avgG = wilderSmooth(gain, n), avgL = wilderSmooth(loss, n);
  var rsi = new Array(close.length);
  for (var i = 0; i < close.length; i++) {{
    if (avgG[i]==null||avgL[i]==null) rsi[i]=null;
    else {{ var rs = avgL[i]==0 ? 999 : avgG[i]/avgL[i]; rsi[i] = 100-100/(1+rs); }}
  }}
  return rsi;
}}

function computeMACD(close, fast, slow, sig) {{
  var emaF = ema(close, fast), emaS = ema(close, slow);
  var dif = new Array(close.length), dea, macd;
  for (var i = 0; i < close.length; i++) dif[i] = emaF[i]-emaS[i];
  dea = ema(dif, sig);
  macd = new Array(close.length);
  for (var i = 0; i < close.length; i++) macd[i] = (dif[i]-dea[i])*2;
  return {{dif:dif,dea:dea,macd:macd}};
}}

function computeBB(close, n, k) {{
  var mid = sma(close, n);
  var upper = new Array(close.length), lower = new Array(close.length);
  for (var i = 0; i < close.length; i++) {{
    if (mid[i]==null) {{ upper[i]=null; lower[i]=null; continue; }}
    var sum = 0; for (var j=i-n+1; j<=i; j++) sum += Math.pow(close[j]-mid[i],2);
    var std = Math.sqrt(sum/n);
    upper[i] = mid[i]+k*std; lower[i] = mid[i]-k*std;
  }}
  return {{mid:mid,upper:upper,lower:lower}};
}}

function computeATR(O,H,L,C,n) {{
  var tr = new Array(H.length);
  tr[0] = H[0]-L[0];
  for (var i = 1; i < H.length; i++) tr[i] = Math.max(H[i]-L[i], Math.abs(H[i]-C[i-1]), Math.abs(L[i]-C[i-1]));
  return wilderSmooth(tr, n);
}}

// ===== 更新参数显示 =====
function updateVal(id) {{
  var el = document.getElementById(id);
  var v = id==='bb-std' ? parseFloat(el.value).toFixed(1) : el.value;
  document.getElementById(id+'-val').textContent = v;
}}

// ===== 取参数 =====
function getParams() {{
  return {{
    rsi_per: parseInt(document.getElementById('rsi-per').value),
    macd_fast: parseInt(document.getElementById('macd-fast').value),
    macd_slow: parseInt(document.getElementById('macd-slow').value),
    macd_sig: parseInt(document.getElementById('macd-sig').value),
    bb_per: parseInt(document.getElementById('bb-per').value),
    bb_std: parseFloat(document.getElementById('bb-std').value),
    atr_per: parseInt(document.getElementById('atr-per').value)
  }};
}}

// ===== 图表实例 =====
var chartBB = echarts.init(document.getElementById('chart-bb'));
var chartRSI = echarts.init(document.getElementById('chart-rsi'));
var chartMACD = echarts.init(document.getElementById('chart-macd'));
var chartATR = echarts.init(document.getElementById('chart-atr'));

var OPT_BASE = {{
  tooltip: {{trigger:'axis'}},
  grid: {{left:'8%',right:'3%',top:'8%',bottom:'5%'}},
  xAxis: {{type:'category',data:dates,axisLabel:{{interval:Math.floor(dates.length/6),rotate:30,fontSize:9,color:'#8892b0'}}}},
}};

// ===== 绘制函数 =====
function drawBB(p) {{
  var bb = computeBB(C, p.bb_per, p.bb_std);
  chartBB.setOption({{
    ...OPT_BASE,
    yAxis:{{type:'value',scale:true,splitLine:{{lineStyle:{{color:'#233554'}}}}}},
    dataZoom:[{{type:'inside',start:0,end:100}},{{type:'slider',bottom:0,height:16}}],
    series:[
      {{name:'close',type:'line',data:C,symbol:'none',lineStyle:{{width:1,color:'#e0e0e0'}},z:2}},
      {{name:'上轨',type:'line',data:bb.upper,symbol:'none',lineStyle:{{width:1,color:UP,type:'dashed',opacity:0.6}},z:1}},
      {{name:'中轨',type:'line',data:bb.mid,symbol:'none',lineStyle:{{width:1,color:'#f39c12',type:'dashed',opacity:0.6}},z:1}},
      {{name:'下轨',type:'line',data:bb.lower,symbol:'none',lineStyle:{{width:1,color:DN,type:'dashed',opacity:0.6}},z:1}},
      {{name:'区间',type:'line',data:bb.upper,lineStyle:{{opacity:0}},areaStyle:{{color:'rgba(100,255,218,0.04)'}},stack:'bb',symbol:'none'}},
      {{name:'fill',type:'line',data:bb.lower,lineStyle:{{opacity:0}},areaStyle:{{color:'rgba(100,255,218,0.04)'}},stack:'bb',symbol:'none'}}
    ]
  }});
}}

function drawRSI(p) {{
  var rsi = computeRSI(C, p.rsi_per);
  chartRSI.setOption({{
    ...OPT_BASE,
    yAxis:{{type:'value',min:0,max:100,splitLine:{{lineStyle:{{color:'#233554'}}}},axisLabel:{{formatter:'{{value}}'}}}},
    dataZoom:[{{type:'inside',start:0,end:100}},{{type:'slider',bottom:0,height:16}}],
    series:[
      {{name:'RSI',type:'line',data:rsi,symbol:'none',lineStyle:{{width:1.5,color:'#64ffda'}},markLine:{{silent:true,symbol:'none',label:{{fontSize:10,color:'#8892b0'}},data:[{{yAxis:70,label:{{formatter:'70 超买'}},lineStyle:{{color:UP,type:'dashed'}}}},{{yAxis:30,label:{{formatter:'30 超卖'}},lineStyle:{{color:DN,type:'dashed'}}}},{{yAxis:50,lineStyle:{{color:'#555',type:'dotted'}}}}]}}}}
    ]
  }});
}}

function drawMACD(p) {{
  var m = computeMACD(C, p.macd_fast, p.macd_slow, p.macd_sig);
  var barData = m.macd.map(function(v,i){{return v==null?null:{{value:v,itemStyle:{{color:v>=0?UP:DN}}}};}});
  chartMACD.setOption({{
    ...OPT_BASE,
    yAxis:{{type:'value',scale:true,splitLine:{{lineStyle:{{color:'#233554'}}}}}},
    dataZoom:[{{type:'inside',start:0,end:100}},{{type:'slider',bottom:0,height:16}}],
    series:[
      {{name:'MACD柱',type:'bar',data:barData,barWidth:1.5}},
      {{name:'DIF',type:'line',data:m.dif,symbol:'none',lineStyle:{{width:1.2,color:'#fff'}}}},
      {{name:'DEA',type:'line',data:m.dea,symbol:'none',lineStyle:{{width:1.2,color:'#f39c12'}}}}
    ]
  }});
}}

function drawATR(p) {{
  var atr = computeATR(O,H,L,C, p.atr_per);
  chartATR.setOption({{
    ...OPT_BASE,
    yAxis:{{type:'value',scale:true,splitLine:{{lineStyle:{{color:'#233554'}}}}}},
    dataZoom:[{{type:'inside',start:0,end:100}},{{type:'slider',bottom:0,height:16}}],
    series:[
      {{name:'ATR',type:'line',data:atr,symbol:'none',lineStyle:{{width:1.5,color:'#8e44ad'}},areaStyle:{{color:'rgba(142,68,173,0.1)'}}}}
    ]
  }});
}}

function redrawAll() {{
  var p = getParams();
  drawBB(p);
  drawRSI(p);
  drawMACD(p);
  drawATR(p);
}}

function resetParams() {{
  document.getElementById('rsi-per').value = 14;
  document.getElementById('macd-fast').value = 12;
  document.getElementById('macd-slow').value = 26;
  document.getElementById('macd-sig').value = 9;
  document.getElementById('bb-per').value = 20;
  document.getElementById('bb-std').value = 2.0;
  document.getElementById('atr-per').value = 14;
  [['rsi','rsi-per'],['macd-fast','macd-fast'],['macd-slow','macd-slow'],['macd-sig','macd-sig'],['bb-per','bb-per'],['bb-std','bb-std'],['atr-per','atr-per']].forEach(function(p){{updateVal(p[0]);}});
  redrawAll();
}}

// 初始绘制
redrawAll();

// 响应式
window.addEventListener('resize', function(){{chartBB.resize();chartRSI.resize();chartMACD.resize();chartATR.resize();}});
</script>
</body>
</html>'''

# 5) 写入文件
out_path = os.path.join(os.path.dirname(__file__), "..", "output", "300308_交互式技术指标工具.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html)
print(f"HTML saved: {out_path}")
print(f"Data points: {len(data_js)}")
print(f"Adj factors: 3 distinct values ({min(adj_map.values())} ~ {max(adj_map.values())})")
