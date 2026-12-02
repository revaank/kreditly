"""Interactive 3D example result card for the landing page."""
from __future__ import annotations

import html

import streamlit.components.v1 as components

from src.translations import t


def render_hero_card():
    e = lambda k, **kw: html.escape(t(k, **kw))
    amt = "₹3,00,000"
    head = e("res_head_good", amt="__AMT__").replace("__AMT__", f'<span class="lime">{amt}</span>')
    page = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:transparent;overflow:hidden;font-family:'Plus Jakarta Sans','Mukta',system-ui,sans-serif;}}
.stage{{height:540px;display:grid;place-items:center;perspective:1300px;padding:44px 52px 40px;}}
.rings{{position:absolute;left:50%;top:50%;width:470px;height:470px;-webkit-mask-image:radial-gradient(circle,#000 60%,transparent 72%);mask-image:radial-gradient(circle,#000 60%,transparent 72%);transform:translate(-50%,-50%);pointer-events:none;}}
.rings i{{position:absolute;inset:0;border-radius:50%;border:1px solid rgba(31,122,77,.16);}}
.rings i:nth-child(2){{inset:55px;border-color:rgba(31,122,77,.12);border-style:dashed;animation:spin 60s linear infinite;}}
.rings i:nth-child(3){{inset:110px;border-color:rgba(198,242,78,.45);}}
.rings b{{position:absolute;top:22%;left:9%;width:8px;height:8px;border-radius:50%;background:#C6F24E;box-shadow:0 0 12px #C6F24E;}}
.rings i:nth-child(1){{animation:spin 40s linear infinite;}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.stage{{position:relative}}
.wrap{{position:relative;width:100%;max-width:440px;transform-style:preserve-3d;will-change:transform;animation:bob 6s ease-in-out infinite;}}
@keyframes bob{{0%,100%{{translate:0 0}}50%{{translate:0 -10px}}}}
.tilt{{position:relative;transform-style:preserve-3d;will-change:transform;transition:transform .08s linear;}}
.card{{position:relative;border-radius:26px;padding:26px 26px 22px;background:#0F1B15;color:#fff;overflow:hidden;
  box-shadow:0 2px 0 rgba(255,255,255,.06) inset,0 40px 80px -30px rgba(15,27,21,.55),0 18px 36px -18px rgba(15,27,21,.45);transform-style:preserve-3d;}}
.card::before{{content:"";position:absolute;inset:0;border-radius:26px;padding:1px;background:linear-gradient(135deg,rgba(198,242,78,.55),rgba(255,255,255,.06) 40%,rgba(74,214,140,.35));
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none;}}
.orb{{position:absolute;right:-90px;top:-110px;width:320px;height:320px;border-radius:50%;background:radial-gradient(circle,rgba(198,242,78,.30),transparent 65%);pointer-events:none;transition:transform .2s ease-out;}}
.glare{{position:absolute;inset:0;border-radius:26px;pointer-events:none;mix-blend-mode:soft-light;opacity:0;transition:opacity .3s;
  background:radial-gradient(circle at var(--gx,50%) var(--gy,50%),rgba(255,255,255,.55),rgba(255,255,255,0) 45%);}}
.wrap:hover .glare{{opacity:1}}
.l1{{transform:translateZ(30px)}} .l2{{transform:translateZ(50px)}} .l3{{transform:translateZ(70px)}}
.top{{display:flex;justify-content:space-between;align-items:center;}}
.eb{{font-size:11px;letter-spacing:.16em;color:#9FB0A6;font-weight:700;text-transform:uppercase}}
.ex{{font-size:11.5px;font-weight:700;color:#0F1B15;background:#C6F24E;border-radius:999px;padding:4px 10px}}
h2{{font-size:27px;font-weight:800;letter-spacing:-.9px;line-height:1.12;margin:14px 0 6px}}
.lime{{color:#C6F24E}}
.sub{{font-size:13.5px;color:#C9D3CC}}
.meter{{margin-top:18px}}
.track{{position:relative;display:flex;gap:4px;height:6px}}
.track i{{flex:1;border-radius:99px;transform:scaleX(0);transform-origin:left;animation:grow .7s cubic-bezier(.2,.8,.2,1) forwards}}
.track i:nth-child(1){{background:#E8675B}} .track i:nth-child(2){{background:#F2B544;animation-delay:.15s}} .track i:nth-child(3){{background:#4AD68C;animation-delay:.3s}}
@keyframes grow{{to{{transform:scaleX(1)}}}}
.mk{{position:absolute;top:50%;left:0;width:18px;height:18px;border-radius:50%;background:#fff;border:3px solid #4AD68C;transform:translate(-50%,-50%);
  box-shadow:0 0 0 5px rgba(74,214,140,.25),0 0 22px rgba(74,214,140,.7);animation:slide 1.4s .5s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes slide{{to{{left:84%}}}}
.labs{{display:grid;grid-template-columns:repeat(3,1fr);font-size:11px;color:#7F8F86;font-weight:600;margin-top:8px}}
.labs span:nth-child(2){{text-align:center}} .labs span:nth-child(3){{text-align:right;color:#7CE8A9;font-weight:800}}
.nums{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:18px}}
.nb{{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.10);border-radius:16px;padding:13px 14px}}
.nb small{{display:block;font-size:11.5px;color:#9FB0A6;font-weight:600}}
.nb b{{display:block;font-size:24px;font-weight:800;letter-spacing:-.6px;margin-top:4px}}
.nb b.g{{color:#C6F24E}}
.chips{{display:flex;gap:6px;flex-wrap:wrap;margin-top:16px;font-size:12px;font-weight:700}}
.chips span{{padding:6px 10px;border-radius:9px;opacity:0;transform:translateY(8px) scale(.9);animation:pop .45s cubic-bezier(.2,.9,.3,1.3) forwards}}
.ok{{background:rgba(74,214,140,.14);color:#7CE8A9}} .cl{{background:rgba(242,181,68,.16);color:#F7CC74}} .mo{{color:#9FB0A6}}
@keyframes pop{{to{{opacity:1;transform:none}}}}
.float{{position:absolute;background:#fff;color:#0F1B15;border-radius:16px;padding:10px 13px;font-size:12px;font-weight:700;display:flex;gap:9px;align-items:center;
  box-shadow:0 24px 40px -18px rgba(15,27,21,.45),0 2px 6px rgba(15,27,21,.08);white-space:nowrap;}}
.float i{{font-style:normal;width:26px;height:26px;border-radius:9px;display:grid;place-items:center;font-size:13px}}
.float small{{display:block;font-size:10.5px;color:#6B766F;font-weight:600}}
.f1{{left:-28px;bottom:-26px;transform:translateZ(95px);animation:fl1 5s ease-in-out infinite}}
.f2{{right:-24px;top:-30px;transform:translateZ(120px);animation:fl2 6s ease-in-out infinite}}
@keyframes fl1{{0%,100%{{translate:0 0}}50%{{translate:0 -8px}}}}
@keyframes fl2{{0%,100%{{translate:0 0}}50%{{translate:0 9px}}}}
.shadow{{position:absolute;left:8%;right:8%;bottom:-38px;height:40px;border-radius:50%;background:radial-gradient(ellipse,rgba(15,27,21,.28),transparent 70%);filter:blur(6px);transform:translateZ(-40px);transition:transform .2s}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}.mk{{left:84%}}.track i{{transform:none}}.chips span{{opacity:1;transform:none}}}}
</style></head><body>
<div class="stage"><div class="rings"><i><b></b></i><i></i><i></i></div><div class="wrap" id="wrap"><div class="tilt" id="tilt">
 <div class="shadow" id="shadow"></div>
 <div class="card">
  <div class="orb" id="orb"></div>
  <div class="top l1"><span class="eb">{e("res_eyebrow")}</span><span class="ex">{e("home_card_example")}</span></div>
  <h2 class="l2">{head}</h2>
  <div class="sub l1">{e("res_sub_good")}</div>
  <div class="meter l2"><div class="track"><i></i><i></i><i></i><span class="mk"></span></div>
   <div class="labs"><span>{e("res_m_work")}</span><span>{e("res_m_almost")}</span><span>{e("res_m_good")}</span></div></div>
  <div class="nums l3">
   <div class="nb"><small>{e("home_card_safely_borrow")}</small><b class="g" data-count="640000" data-inr="1">₹0</b></div>
   <div class="nb"><small>{e("res_lenders_fit")}</small><b><span data-count="10">0</span> / 15</b></div>
  </div>
  <div class="chips l2"><span class="ok" style="animation-delay:1.1s">● SBI</span><span class="ok" style="animation-delay:1.2s">● HDFC</span><span class="ok" style="animation-delay:1.3s">● ICICI</span><span class="cl" style="animation-delay:1.4s">● IndusInd</span><span class="mo" style="animation-delay:1.5s">{e("home_card_more_lenders")}</span></div>
  <div class="glare" id="glare"></div>
 </div>
 <div class="float f1"><i style="background:#E6F4EC;color:#1F7A4D">✓</i><div><small>{e("res_salary_on_emi")}</small>23% · under 50%</div></div>
 <div class="float f2"><i style="background:#0F1B15;color:#C6F24E">₹</i><div><small>{e("res_n_emi")}</small>₹9,822</div></div>
</div></div></div>
<script>
const wrap=document.getElementById('wrap'),tilt=document.getElementById('tilt'),glare=document.getElementById('glare'),orb=document.getElementById('orb'),shadow=document.getElementById('shadow');
let tx=0,ty=0,cx=0,cy=0,hover=false,t0=performance.now();
function setTarget(x,y){{const r=wrap.getBoundingClientRect();const px=(x-r.left)/r.width,py=(y-r.top)/r.height;tx=(px-.5)*22;ty=(.5-py)*18;
 glare.style.setProperty('--gx',(px*100)+'%');glare.style.setProperty('--gy',(py*100)+'%');}}
document.addEventListener('mousemove',e=>{{hover=true;setTarget(e.clientX,e.clientY)}});
document.addEventListener('mouseleave',()=>{{hover=false}});
document.addEventListener('touchmove',e=>{{hover=true;const p=e.touches[0];setTarget(p.clientX,p.clientY)}},{{passive:true}});
document.addEventListener('touchend',()=>{{hover=false}});
function loop(now){{
 if(!hover){{const s=(now-t0)/1000;tx=Math.sin(s*.6)*7;ty=Math.cos(s*.5)*5;}}
 cx+=(tx-cx)*.08;cy+=(ty-cy)*.08;
 tilt.style.transform=`rotateY(${{cx}}deg) rotateX(${{cy}}deg)`;
 orb.style.transform=`translate(${{-cx*2}}px,${{cy*2}}px)`;
 shadow.style.transform=`translateZ(-40px) translateX(${{-cx*1.5}}px) scale(${{1-Math.abs(cy)/80}})`;
 requestAnimationFrame(loop);}}
if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches) requestAnimationFrame(loop);
const fmt=n=>'₹'+Math.round(n).toLocaleString('en-IN');
document.querySelectorAll('[data-count]').forEach(el=>{{const end=+el.dataset.count,inr=el.dataset.inr,st=performance.now()+500,d=1400;
 function step(now){{const p=Math.min(1,Math.max(0,(now-st)/d)),v=end*(1-Math.pow(1-p,3));el.textContent=inr?fmt(v):Math.round(v);if(p<1)requestAnimationFrame(step);}}
 requestAnimationFrame(step);}});
</script></body></html>"""
    components.html(page, height=540)
