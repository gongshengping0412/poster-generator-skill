#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
海报模板引擎 — poster-generator skill 核心组件
提供 3 个函数：make_css() / make_js() / gen_html()
通过 exec(open(...).read()) 加载后直接调用
"""
import os

# ===== 通用模板函数 =====
def make_css(main, main2, dark, darkest, glow_rgb, diamond_rgb, hl_light, hl_lighter, pill_dot, pill_dot_shadow,
             op_color, op_color2, op_dark, sc_color, sc_color2, sc_dark, sc_bg, sc_border, shadow_rgb, bg_end=None):
    """生成参数化的海报 CSS。参数说明见 SKILL.md references/color_themes.md"""
    return '''@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;600;700;900&display=swap');
*{margin:0;padding:0;box-sizing:border-box;}
body{background:#111827;display:flex;justify-content:center;align-items:center;flex-direction:column;min-height:100vh;padding:20px;font-family:'Noto Sans SC',-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;}
.export-bar{display:flex;gap:10px;margin-bottom:16px;}
.export-btn{display:inline-flex;align-items:center;gap:8px;padding:10px 24px;border:none;border-radius:10px;font-family:inherit;font-size:14px;font-weight:600;cursor:pointer;transition:all .2s ease;color:#fff;background:linear-gradient(135deg,'''+main+''','''+main2+''');box-shadow:0 4px 16px '''+shadow_rgb+''';}
.export-btn:hover{transform:translateY(-2px);}
.export-btn.exporting{opacity:0.7;pointer-events:none;}
.export-tip{color:rgba(255,255,255,0.45);font-size:12px;margin-top:10px;text-align:center;}
.poster{width:480px;height:853px;position:relative;overflow:hidden;border-radius:16px;box-shadow:0 40px 100px '''+shadow_rgb+''',0 0 0 1px rgba(255,255,255,0.05);-webkit-font-smoothing:antialiased;}
.poster-bg{position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 130% 50% at 90% 5%,rgba('''+glow_rgb+''',0.35) 0%,transparent 55%),radial-gradient(ellipse 80% 40% at 50% 50%,rgba('''+glow_rgb+''',0.15) 0%,transparent 60%),radial-gradient(ellipse 70% 50% at 10% 90%,rgba('''+glow_rgb+''',0.40) 0%,transparent 50%),linear-gradient(170deg,'''+main+''' 0%,'''+dark+''' 28%,'''+darkest+''' 52%,'''+(bg_end or darkest)+''' 100%);}
.grid-bg{position:absolute;inset:0;z-index:1;opacity:0.035;background-image:linear-gradient(rgba(255,255,255,.6) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.6) 1px,transparent 1px);background-size:36px 36px;}
.deco{position:absolute;z-index:1;pointer-events:none;}
.glow-tr{width:300px;height:300px;top:-90px;right:-100px;background:radial-gradient(circle,rgba('''+glow_rgb+''',0.22),transparent 70%);border-radius:50%;}
.glow-bl{width:240px;height:240px;bottom:40px;left:-90px;background:radial-gradient(circle,rgba('''+glow_rgb+''',0.14),transparent 70%);border-radius:50%;}
.glow-mid{width:220px;height:220px;top:310px;right:-50px;background:radial-gradient(circle,rgba('''+glow_rgb+''',0.10),transparent 70%);border-radius:50%;}
.ring-1{width:75px;height:75px;top:140px;right:16px;border:2px solid rgba(255,255,255,0.07);border-radius:50%;animation:drift 9s ease-in-out infinite;}
.ring-2{width:40px;height:40px;top:245px;left:18px;border:1.5px solid rgba(255,255,255,0.055);border-radius:50%;animation:drift 7s ease-in-out 1.5s infinite;}
.ring-3{width:52px;height:52px;top:415px;right:26px;border:1.5px solid rgba(255,255,255,0.045);border-radius:50%;animation:drift 8s ease-in-out 2s infinite;}
.ring-4{width:30px;height:30px;bottom:120px;left:26px;border:1.2px solid rgba(255,255,255,0.04);border-radius:50%;animation:drift 10s ease-in-out 3s infinite;}
.diamond-1{width:14px;height:14px;top:210px;right:46px;background:rgba('''+diamond_rgb+''',0.16);border-radius:3px;transform:rotate(45deg);animation:drift 6s ease-in-out .8s infinite;}
.diamond-2{width:9px;height:9px;bottom:200px;left:36px;background:rgba('''+diamond_rgb+''',0.12);border-radius:2px;transform:rotate(45deg);animation:drift 8s ease-in-out 2.5s infinite;}
.diamond-3{width:10px;height:10px;top:390px;left:16px;background:rgba('''+diamond_rgb+''',0.10);border-radius:2px;transform:rotate(45deg);animation:drift 7s ease-in-out 1.2s infinite;}
.diamond-4{width:7px;height:7px;bottom:280px;right:24px;background:rgba('''+diamond_rgb+''',0.09);border-radius:2px;transform:rotate(45deg);animation:drift 9s ease-in-out 4s infinite;}
.svg-deco{top:0;left:0;width:100%;height:100%;}.svg-deco svg{width:100%;height:100%;}
.dots{display:grid;gap:7px;}.dots span{width:2.5px;height:2.5px;background:rgba(255,255,255,0.10);border-radius:50%;}
.dots-a{top:365px;left:14px;grid-template-columns:repeat(3,7px);}.dots-b{top:575px;right:14px;grid-template-columns:repeat(3,7px);}
.dots-c{top:190px;right:12px;grid-template-columns:repeat(2,7px);}.dots-d{bottom:105px;left:12px;grid-template-columns:repeat(2,7px);}
.divider-glow{position:absolute;z-index:2;pointer-events:none;height:1px;left:26px;right:26px;background:linear-gradient(90deg,transparent,rgba('''+diamond_rgb+''',0.12),transparent);}
@keyframes drift{0%,100%{transform:translateY(0);}50%{transform:translateY(-8px);}}
@keyframes pulse{0%,100%{opacity:0.6;}50%{opacity:1;}}
.content{position:relative;z-index:10;height:100%;display:flex;flex-direction:column;padding:0;}
.section-title{flex:0 0 auto;padding:16px 22px 10px;}
.section-operation{flex:1 1 0;display:flex;flex-direction:column;padding:0 22px;min-height:0;}
.section-scene{flex:0 0 auto;padding:8px 22px 12px;}
.header{display:flex;align-items:center;gap:7px;margin-bottom:10px;}
.logo-wrap{width:28px;height:28px;background:#fff;border-radius:7px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 10px rgba(0,0,0,0.20);}
.logo-wrap img{width:20px;height:20px;object-fit:contain;}
.brand-txt{color:#fff;font-size:13px;font-weight:700;letter-spacing:.5px;}
.brand-sep{width:1px;height:12px;background:rgba(255,255,255,0.22);margin:0 2px;}
.brand-sub{color:rgba(255,255,255,0.6);font-size:9.5px;}
.hero{text-align:center;margin-bottom:8px;}
.hero-pill{display:inline-flex;align-items:center;gap:4px;background:rgba(255,255,255,0.10);backdrop-filter:blur(6px);border:1px solid rgba(255,255,255,0.13);border-radius:15px;padding:0 11px;margin-bottom:6px;height:22px;}
.hero-pill-dot{width:5px;height:5px;background:'''+pill_dot+''';border-radius:50%;box-shadow:0 0 6px '''+pill_dot_shadow+''';animation:pulse 2s ease-in-out infinite;flex-shrink:0;}
.hero-pill span{color:rgba(255,255,255,0.85);font-size:9.5px;font-weight:500;line-height:22px;}
.hero h1{color:#fff;font-size:25px;font-weight:900;line-height:1.2;letter-spacing:1.3px;margin-bottom:5px;text-shadow:0 2px 18px rgba(0,0,0,0.25);}
.hero h1 .hl{background:linear-gradient(90deg,'''+hl_light+''','''+hl_lighter+''');-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;margin-left:2px;}
.hero-sub{color:rgba(255,255,255,0.65);font-size:10.5px;line-height:1.45;}
.highlight-bar{display:flex;justify-content:center;gap:18px;margin-top:8px;margin-bottom:5px;}
.highlight-item{display:flex;flex-direction:column;align-items:center;gap:1px;}
.highlight-num{color:#fff;font-size:18px;font-weight:900;text-shadow:0 2px 12px rgba(0,0,0,0.2);line-height:1.1;}
.highlight-num small{font-size:10px;font-weight:600;opacity:0.8;}
.highlight-label{color:rgba(255,255,255,0.50);font-size:8.5px;font-weight:500;letter-spacing:.4px;}
.tags{display:flex;justify-content:center;gap:6px;margin-top:2px;}
.tag{display:inline-block;text-align:center;background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.10);border-radius:5px;padding:0 9px;color:rgba(255,255,255,0.80);font-size:9.5px;font-weight:500;height:22px;line-height:22px;}
.card{background:rgba(255,255,255,0.97);border-radius:13px;box-shadow:0 8px 28px rgba(0,0,0,0.10),0 1px 2px rgba(0,0,0,0.04);position:relative;overflow:hidden;}
.card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;}
.card-hd{display:flex;align-items:center;gap:5px;margin-bottom:6px;}
.card-ico{width:22px;height:22px;border-radius:6px;color:#fff;font-size:11px;flex-shrink:0;line-height:22px;text-align:center;}
.card-ttl{font-size:13px;font-weight:700;color:#111;letter-spacing:.3px;}
.card-op{flex:1;display:flex;flex-direction:column;padding:12px 13px 10px;min-height:0;}
.card-op::before{background:linear-gradient(90deg,'''+op_color+''','''+op_color2+''');}
.card-op .card-ico{background:linear-gradient(135deg,'''+op_color+''','''+op_dark+''');}
.step{display:flex;gap:8px;margin-bottom:5px;align-items:flex-start;}
.step-n{width:17px;height:17px;background:linear-gradient(135deg,'''+op_color+''','''+op_color2+''');color:#fff;border-radius:50%;font-size:9px;font-weight:700;flex-shrink:0;margin-top:1px;line-height:17px;text-align:center;}
.step-body{flex:1;}.step-label{font-size:11px;font-weight:600;color:#1a1a2e;margin-bottom:1px;}
.step-desc{font-size:9.5px;color:#555;line-height:1.4;}
.ui-demo{margin-top:6px;display:flex;gap:8px;flex:1 1 0;min-height:0;overflow:hidden;}
.ui-demo.single{gap:0;}
.ui-box{flex:1;border-radius:10px;overflow:hidden;border:1.5px solid #DBEAFE;background:#fff;box-shadow:0 4px 12px rgba(59,130,246,0.08),0 1px 3px rgba(0,0,0,0.06);display:flex;flex-direction:column;min-height:0;}
.ui-box.full{flex:1;}
.ui-box-img{flex:1 1 0;min-height:0;overflow:hidden;display:flex;align-items:center;justify-content:center;padding:4px;background:linear-gradient(180deg,#F8FAFF 0%,#EFF6FF 100%);}
.ui-box-img img{max-width:100%;max-height:100%;display:block;object-fit:contain;border-radius:4px;filter:drop-shadow(0 2px 4px rgba(0,0,0,0.06));}
.ui-box-cap{text-align:center;padding:0 6px;font-size:7.5px;color:#fff;font-weight:600;height:20px;line-height:20px;background:linear-gradient(90deg,'''+op_color+''','''+op_color2+''');flex-shrink:0;letter-spacing:0.3px;}
.ui-side{width:90px;flex-shrink:0;display:flex;flex-direction:column;gap:6px;justify-content:center;padding:6px;}
.ui-side-item{background:#EFF6FF;border:1px solid #DBEAFE;border-radius:8px;padding:6px;text-align:center;}
.ui-side-ico{font-size:16px;margin-bottom:2px;}.ui-side-txt{font-size:7px;color:'''+op_color+''';font-weight:600;line-height:1.3;}
.card-sc{padding:11px 13px 9px;margin-bottom:8px;}
.card-sc::before{background:linear-gradient(90deg,'''+sc_color+''','''+sc_color2+''');}
.card-sc .card-ico{background:linear-gradient(135deg,'''+sc_color+''','''+sc_dark+''');}
.sc{display:flex;gap:7px;margin-bottom:6px;padding:7px 9px;background:'''+sc_bg+''';border-radius:7px;border:1px solid '''+sc_border+''';}
.sc:last-child{margin-bottom:0;}
.sc-icon{width:26px;height:26px;background:linear-gradient(135deg,'''+sc_border+''','''+sc_bg+''');border-radius:6px;font-size:13px;flex-shrink:0;line-height:26px;text-align:center;}
.sc-body{flex:1;}.sc-ttl{font-size:10.5px;font-weight:600;color:#111;margin-bottom:1px;}
.sc-desc{font-size:9px;color:#666;line-height:1.4;}
.sc-val{display:inline-block;margin-top:3px;background:linear-gradient(135deg,'''+sc_color+''','''+sc_dark+''');color:#fff;padding:0 7px;border-radius:7px;font-size:8px;font-weight:600;height:16px;line-height:16px;box-shadow:0 2px 5px rgba(0,0,0,0.15);}
.footer{padding-top:6px;}
.footer-icons{display:flex;justify-content:center;gap:14px;margin-bottom:6px;}
.footer-i{display:flex;flex-direction:column;align-items:center;gap:2px;}
.footer-i-ico{width:26px;height:26px;background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.10);border-radius:7px;font-size:12px;line-height:26px;text-align:center;}
.footer-i-txt{color:rgba(255,255,255,0.55);font-size:7.5px;font-weight:500;}
.footer-line{height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.12),transparent);margin-bottom:6px;}
.footer-slogan{color:rgba(255,255,255,0.38);font-size:8px;letter-spacing:.7px;}'''

def make_js(hl_color, sc_grad0, sc_grad1):
    """生成导出修复 JS（渐变文字替色、Canvas 重绘）"""
    return '''function fixGradientText(c){var els=c.querySelectorAll('.hl'),r=[];els.forEach(function(el){var o={background:el.style.background,backgroundImage:el.style.backgroundImage,webkitBackgroundClip:el.style.webkitBackgroundClip,backgroundClip:el.style.backgroundClip,webkitTextFillColor:el.style.webkitTextFillColor,color:el.style.color};el.style.background='none';el.style.backgroundImage='none';el.style.webkitBackgroundClip='unset';el.style.backgroundClip='unset';el.style.webkitTextFillColor="'''+hl_color+'''";el.style.color="'''+hl_color+'''";r.push(function(){Object.assign(el.style,o);});});return function(){r.forEach(function(fn){fn();});};}
function replaceScValWithCanvas(c,s){var els=c.querySelectorAll('.sc-val'),r=[];els.forEach(function(el){var cw=el.offsetWidth,ch=el.offsetHeight,pw=Math.round(cw*s),ph=Math.round(ch*s);var cv=document.createElement('canvas');cv.width=pw;cv.height=ph;cv.style.cssText='width:'+cw+'px;height:'+ch+'px;display:inline-block;vertical-align:middle;margin-top:3px;border-radius:7px;';var ctx=cv.getContext('2d');var grad=ctx.createLinearGradient(0,0,pw,ph);grad.addColorStop(0,"'''+sc_grad0+'''");grad.addColorStop(1,"'''+sc_grad1+'''");ctx.fillStyle=grad;var rr=7*s;ctx.beginPath();ctx.moveTo(rr,0);ctx.lineTo(pw-rr,0);ctx.quadraticCurveTo(pw,0,pw,rr);ctx.lineTo(pw,ph-rr);ctx.quadraticCurveTo(pw,ph,pw-rr,ph);ctx.lineTo(rr,ph);ctx.quadraticCurveTo(0,ph,0,ph-rr);ctx.lineTo(0,rr);ctx.quadraticCurveTo(0,0,rr,0);ctx.closePath();ctx.fill();var text=el.textContent.trim();var fs=8*s;ctx.fillStyle='#fff';ctx.font='600 '+fs+'px "Noto Sans SC",-apple-system,sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(text,pw/2,ph/2);el.style.display='none';el.parentElement.appendChild(cv);r.push(function(){cv.remove();el.style.display='';});});return function(){r.forEach(function(fn){fn();});};}
function replaceImgsWithCanvas(c,s){var imgs=c.querySelectorAll('.ui-box-img img'),r=[];imgs.forEach(function(img){var p=img.parentElement,cw=p.clientWidth,ch=p.clientHeight,pw=Math.round(cw*s),ph=Math.round(ch*s);var cv=document.createElement('canvas');cv.width=pw;cv.height=ph;cv.style.cssText='width:'+cw+'px;height:'+ch+'px;display:block;border-radius:4px;';var ctx=cv.getContext('2d');ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';var bgG=ctx.createLinearGradient(0,0,0,ph);bgG.addColorStop(0,'#F8FAFF');bgG.addColorStop(1,'#EFF6FF');ctx.fillStyle=bgG;ctx.fillRect(0,0,pw,ph);var iw=img.naturalWidth||img.width,ih=img.naturalHeight||img.height;if(iw&&ih){var sc=Math.min(pw/iw,ph/ih)*0.92,dw=iw*sc,dh=ih*sc;ctx.save();ctx.shadowColor='rgba(0,0,0,0.08)';ctx.shadowBlur=8*s;ctx.shadowOffsetY=2*s;var rr=4*s,dx=(pw-dw)/2,dy=(ph-dh)/2;ctx.beginPath();ctx.moveTo(dx+rr,dy);ctx.lineTo(dx+dw-rr,dy);ctx.quadraticCurveTo(dx+dw,dy,dx+dw,dy+rr);ctx.lineTo(dx+dw,dy+dh-rr);ctx.quadraticCurveTo(dx+dw,dy+dh,dx+dw-rr,dy+dh);ctx.lineTo(dx+rr,dy+dh);ctx.quadraticCurveTo(dx,dy+dh,dx,dy+dh-rr);ctx.lineTo(dx,dy+rr);ctx.quadraticCurveTo(dx,dy,dx+rr,dy);ctx.closePath();ctx.clip();ctx.drawImage(img,dx,dy,dw,dh);ctx.restore();}img.style.display='none';p.appendChild(cv);r.push(function(){cv.remove();img.style.display='';});});return function(){r.forEach(function(fn){fn();});};}
async function exportAsPNG(scale){var s=Math.max(scale,3);var btn=event.currentTarget,orig=btn.innerHTML;btn.classList.add('exporting');btn.innerHTML='正在生成...';var p=document.querySelector('.poster');var rt=fixGradientText(p);var rv=replaceScValWithCanvas(p,s);var ri=replaceImgsWithCanvas(p,s);try{var cv=await html2canvas(p,{scale:s,useCORS:true,allowTaint:true,backgroundColor:null,width:480,height:853,logging:false});var a=document.createElement('a');a.download='FILENAME@'+s+'x.png';a.href=cv.toDataURL('image/png');a.click();}catch(e){alert(e.message);}finally{ri();rv();rt();btn.classList.remove('exporting');btn.innerHTML=orig;}}'''

def gen_html(css, js, c):
    """生成完整的海报 HTML 文件内容"""
    is_single = len(c["imgs"]) == 1
    stats_h="".join([f'<div class="highlight-item"><span class="highlight-num">{n}<small>{u}</small></span><span class="highlight-label">{l}</span></div>' for n,u,l in c["stats"]])
    tags_h="".join([f'<div class="tag">{t}</div>' for t in c["tags"]])
    footer_h="".join([f'<div class="footer-i"><div class="footer-i-ico">{f[0]}</div><span class="footer-i-txt">{f[1]}</span></div>' for f in c["footer"]])
    if is_single:
        side_h="".join([f'<div class="ui-side-item"><div class="ui-side-ico">{s[0]}</div><div class="ui-side-txt">{s[1]}</div></div>' for s in c.get("side",[])])
        demo=f'<div class="ui-demo single"><div class="ui-box full"><div class="ui-box-img"><img src="assets/{c["imgs"][0]}" alt=""></div><div class="ui-box-cap">{c["tips"][0]}</div></div><div class="ui-side">{side_h}</div></div>'
    else:
        demo=f'<div class="ui-demo"><div class="ui-box"><div class="ui-box-img"><img src="assets/{c["imgs"][0]}" alt=""></div><div class="ui-box-cap">{c["tips"][0]}</div></div><div class="ui-box"><div class="ui-box-img"><img src="assets/{c["imgs"][1]}" alt=""></div><div class="ui-box-cap">{c["tips"][1]}</div></div></div>'
    scenes=""
    for sc in c["scenes"]:
        scenes+=f'<div class="sc"><div class="sc-icon">{sc[0]}</div><div class="sc-body"><div class="sc-ttl">{sc[1]}</div><div class="sc-desc">{sc[2]}</div><div class="sc-val">{sc[3]}</div></div></div>'
    return f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>腾讯文档 · {c["cat"]} · {c["short"]}</title><style>{css}</style></head><body>
<div class="export-bar"><button class="export-btn" onclick="exportAsPNG(3)">导出高清 PNG（3x）</button><button class="export-btn" style="background:linear-gradient(135deg,{c["btn2_c1"]},{c["btn2_c2"]});box-shadow:0 4px 16px {c["btn2_shadow"]};" onclick="exportAsPNG(4)">导出超清 PNG（4x）</button></div>
<div class="poster"><div class="poster-bg"></div><div class="grid-bg"></div>
<div class="deco glow-tr"></div><div class="deco glow-bl"></div><div class="deco glow-mid"></div>
<div class="deco ring-1"></div><div class="deco ring-2"></div><div class="deco ring-3"></div><div class="deco ring-4"></div>
<div class="deco diamond-1"></div><div class="deco diamond-2"></div><div class="deco diamond-3"></div><div class="deco diamond-4"></div>
<div class="deco svg-deco"><svg viewBox="0 0 480 853" fill="none"><path d="M-20 170 Q130 195 110 270 Q90 340 210 320" stroke="rgba(255,255,255,0.035)" stroke-width="1.5"/><path d="M510 500 Q390 515 370 580 Q350 640 270 620" stroke="rgba(255,255,255,0.035)" stroke-width="1.5"/><circle cx="110" cy="270" r="2" fill="rgba(255,255,255,0.13)"/><circle cx="370" cy="580" r="2" fill="rgba(255,255,255,0.10)"/></svg></div>
<div class="deco dots dots-a"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
<div class="deco dots dots-b"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
<div class="deco dots dots-c"><span></span><span></span><span></span><span></span><span></span><span></span></div>
<div class="deco dots dots-d"><span></span><span></span><span></span><span></span></div>
<div class="divider-glow" style="top:222px;"></div><div class="divider-glow" style="top:555px;"></div>
<div class="content">
  <div class="section-title">
    <div class="header"><div class="logo-wrap"><img src="assets/logo.png" alt="腾讯文档"></div><span class="brand-txt">腾讯文档</span><span class="brand-sep"></span><span class="brand-sub">功能指南</span></div>
    <div class="hero"><div class="hero-pill"><span class="hero-pill-dot"></span><span>{c["pill"]}</span></div><h1>{c["hl"]}</h1><p class="hero-sub">{c["sub1"]}<br>{c["sub2"]}</p></div>
    <div class="highlight-bar">{stats_h}</div><div class="tags">{tags_h}</div>
  </div>
  <div class="section-operation"><div class="card card-op">
    <div class="card-hd"><div class="card-ico">⚡</div><span class="card-ttl">操作路径</span></div>
    <div class="step"><div class="step-n">1</div><div class="step-body"><div class="step-label">{c["s1t"]}</div><div class="step-desc">{c["s1d"]}</div></div></div>
    <div class="step"><div class="step-n">2</div><div class="step-body"><div class="step-label">{c["s2t"]}</div><div class="step-desc">{c["s2d"]}</div></div></div>
    {demo}
  </div></div>
  <div class="section-scene"><div class="card card-sc">
    <div class="card-hd"><div class="card-ico">🎯</div><span class="card-ttl">应用场景</span></div>
    {scenes}
  </div>
  <div class="footer"><div class="footer-icons">{footer_h}</div><div class="footer-line"></div><div class="footer-slogan">腾讯文档 · 让协作更高效</div></div>
  </div>
</div></div>
<p class="export-tip">480x853 · {c["cat"]}-{c["short"]}</p>
<script src="https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js"></script>
<script>{js}</script></body></html>'''
