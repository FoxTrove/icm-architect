// Renders the 3D listing images. Run from a folder holding bg.png (Higgsfield desk scene, 2700x2025) and the flat 01-hero.png..05-inside.png renders; writes m_<name>.png. Needs node playwright.
const {chromium}=require('playwright');const fs=require('fs');
const bg=fs.existsSync('bg.png')?'url(bg.png) center/cover':'radial-gradient(ellipse at 50% 40%,#e9d8c4,#c9ad90)';
const tilt={ '01-hero':[20,0,0], '02-estimates':[20,0,0], '03-jobs':[20,0,0], '04-dashboard':[20,0,0], '05-inside':[20,0,0]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2700,height:2025}});
for(const k of Object.keys(tilt)){const [rx,ry,rz]=tilt[k];
const html=`<html><body style="margin:0;width:2700px;height:2025px;background:${bg};overflow:hidden;display:flex;align-items:center;justify-content:center;perspective:4200px;perspective-origin:50% 30%">
<div style="position:relative;width:2000px;height:1500px;transform:rotateX(${rx}deg) rotateY(${ry}deg) rotateZ(${rz}deg);transform-style:preserve-3d;margin-top:20px">
 <div style="position:absolute;inset:0;transform:translateZ(-26px);background:#d9d4cc;border-radius:10px;box-shadow:0 70px 90px rgba(60,35,10,.38),0 20px 30px rgba(60,35,10,.25)"></div>
 <div style="position:absolute;inset:0;transform:translateZ(-13px);background:#ece8e1;border-radius:10px"></div>
 <img src="${k}.png" style="position:absolute;inset:0;width:100%;height:100%;border-radius:10px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)">
 <div style="position:absolute;inset:0;border-radius:10px;background:linear-gradient(125deg,rgba(255,255,255,.18),rgba(255,255,255,0) 40%,rgba(0,0,0,.05))"></div>
</div></body></html>`;
fs.writeFileSync('mock_'+k+'.html',html);await p.goto('file://'+process.cwd()+'/mock_'+k+'.html');await p.screenshot({path:'m_'+k+'.png'});}
await b.close();})();
