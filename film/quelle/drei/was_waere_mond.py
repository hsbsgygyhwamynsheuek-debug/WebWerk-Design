# -*- coding: utf-8 -*-
"""Baut seite.html fuer "Was waere, wenn der Mond verschwindet?" aus zeit.json (Satz- und Wortzeiten).
python3 was_waere_mond.py <ordner>"""
import json, sys
D = sys.argv[1]
Z = json.load(open(D+'/zeit.json'))
html = r'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;background:#000;overflow:hidden}#w{position:relative;width:1080px;height:1920px}canvas{display:block}
#kopf{position:absolute;top:230px;left:50px;right:50px;text-align:center;font:900 76px "Inter Display",Inter,Arial;line-height:1.06;color:#fff;text-transform:uppercase;text-shadow:0 5px 0 #000,0 0 30px rgba(0,0,0,.8)}
#kopf b{color:#ffd23f}
#kap{position:absolute;left:50px;right:50px;top:1500px;text-align:center;font:900 82px "Inter Display",Inter,Arial;color:#fff;text-transform:uppercase;text-shadow:0 5px 0 #000,0 0 24px #000}
#tag{position:absolute;left:50px;top:110px;background:#ffd23f;color:#000;font:900 32px Inter,Arial;padding:10px 20px;border-radius:12px}
#zahl{position:absolute;right:60px;top:90px;font:900 120px "Inter Display",Inter,Arial;color:#ffd23f;opacity:0;text-shadow:0 0 30px rgba(255,210,63,.6)}
</style></head><body><div id="w"><canvas id="c" width="1080" height="1920"></canvas>
<div id="tag">WAS WÄRE, WENN #1</div><div id="zahl"></div><div id="kopf"></div><div id="kap"></div></div>
<script src="three.min.js"></script><script>
const Z=__Z__, S=Z.S, D=Z.D; window.FILM_DAUER=D;
const r=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
r.setPixelRatio(1); r.setSize(1080,1920,false); r.outputEncoding=THREE.sRGBEncoding;
const sz=new THREE.Scene(); sz.background=new THREE.Color(0x02030a);
const cam=new THREE.PerspectiveCamera(40,1080/1920,0.1,500);
let seed=3; const rnd=()=>{seed=(seed*1664525+1013904223)>>>0; return seed/4294967296;};
const sp=new Float32Array(3000*3); for(let i=0;i<3000;i++){const u=rnd()*2-1,a=rnd()*6.283,rr=150; sp.set([Math.sqrt(1-u*u)*Math.cos(a)*rr,u*rr,Math.sqrt(1-u*u)*Math.sin(a)*rr],i*3);}
const sg=new THREE.BufferGeometry(); sg.setAttribute('position',new THREE.BufferAttribute(sp,3)); sz.add(new THREE.Points(sg,new THREE.PointsMaterial({color:0xffffff,size:.35,sizeAttenuation:true})));
function erdTex(nacht){ const c=document.createElement('canvas'); c.width=1024; c.height=512; const g=c.getContext('2d');
  const img=g.createImageData(1024,512), d=img.data;
  for(let y=0;y<512;y++) for(let x=0;x<1024;x++){ const lo=x/1024*6.283, la=(y/512-.5)*3.1416;
    const n=Math.sin(lo*2+1.3)*Math.cos(la*3)+0.6*Math.sin(lo*5+la*4)+0.35*Math.sin(lo*11-la*7)+0.2*Math.sin(lo*23+la*19);
    const land=n>0.45, eis=Math.abs(la)>1.28, i=(y*1024+x)*4;
    if(nacht){ const hsh=Math.sin(x*12.9898+y*78.233)*43758.5453, l=land&&!eis&&(hsh-Math.floor(hsh))<0.06&&Math.abs(la)<1.1; d[i]=l?255:0; d[i+1]=l?200:0; d[i+2]=l?110:0; d[i+3]=255; }
    else if(eis){ d[i]=235;d[i+1]=242;d[i+2]=250; d[i+3]=255; }
    else if(land){ const h=n-0.45; d[i]=60+h*120; d[i+1]=120+h*40; d[i+2]=55; d[i+3]=255; }
    else { d[i]=18; d[i+1]=60+30*Math.cos(la); d[i+2]=140+40*Math.cos(la); d[i+3]=255; } }
  g.putImageData(img,0,0); const t=new THREE.CanvasTexture(c); t.encoding=THREE.sRGBEncoding; return t; }
const erdMat=new THREE.MeshStandardMaterial({map:erdTex(false),emissiveMap:erdTex(true),emissive:0xffffff,emissiveIntensity:0,roughness:.85});
const achse=new THREE.Group(); sz.add(achse);
const erde=new THREE.Mesh(new THREE.SphereGeometry(1.5,64,48),erdMat); achse.add(erde);
const stab=new THREE.Mesh(new THREE.CylinderGeometry(.015,.015,4.4,8),new THREE.MeshBasicMaterial({color:0xffd23f,transparent:true,opacity:0})); achse.add(stab);
const atmo=new THREE.Mesh(new THREE.SphereGeometry(1.58,48,32),new THREE.MeshBasicMaterial({color:0x5aa8ff,transparent:true,opacity:.12,side:THREE.BackSide,blending:THREE.AdditiveBlending})); sz.add(atmo);
const flut=new THREE.Mesh(new THREE.SphereGeometry(1.52,48,32),new THREE.MeshBasicMaterial({color:0x3fb7ff,transparent:true,opacity:0,depthWrite:false})); sz.add(flut);
const mc=document.createElement('canvas'); mc.width=256; mc.height=128; const mg=mc.getContext('2d'); mg.fillStyle='#b9b6ae'; mg.fillRect(0,0,256,128);
for(let i=0;i<70;i++){ mg.fillStyle=`rgba(90,88,84,${.25+rnd()*.4})`; mg.beginPath(); mg.arc(rnd()*256,rnd()*128,2+rnd()*12,0,7); mg.fill(); }
const mt=new THREE.CanvasTexture(mc); mt.encoding=THREE.sRGBEncoding;
const mond=new THREE.Mesh(new THREE.SphereGeometry(.42,48,32),new THREE.MeshStandardMaterial({map:mt,roughness:1})); sz.add(mond);
const MP=2500, mpos=new Float32Array(MP*3), mdir=[]; for(let i=0;i<MP;i++){const u=rnd()*2-1,a=rnd()*6.283; mdir.push([Math.sqrt(1-u*u)*Math.cos(a),u,Math.sqrt(1-u*u)*Math.sin(a),0.5+rnd()]);}
const mpg=new THREE.BufferGeometry(); mpg.setAttribute('position',new THREE.BufferAttribute(mpos,3));
const mpm=new THREE.PointsMaterial({color:0xdedad0,size:.05,transparent:true,opacity:0,depthWrite:false}); sz.add(new THREE.Points(mpg,mpm));
const sonne=new THREE.DirectionalLight(0xffffff,1.6); sonne.position.set(-10,2,6); sz.add(sonne); sz.add(new THREE.AmbientLight(0x1a2033,.5));
const kl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), eIO=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, mix=(a,b,f)=>a+(b-a)*f;
const KOPF=['Was wäre, wenn der <b>Mond</b> verschwindet?','<b>3 Dinge</b> würden passieren','<b>1.</b> Die Nächte','<b>Stockfinster</b>','<b>2.</b> Ebbe &amp; Flut','Nur noch die <b>Sonne</b>','<b>3.</b> Die Erdachse','<b>Extreme</b> Jahreszeiten','<b>3,8 cm</b> pro Jahr','Was soll ich als <b>Nächstes</b> machen?'];
window.render=function(t){
  let k=0; for(let i=0;i<S.length;i++) if(t>=S[i]) k=i; const lt=t-S[k];
  const weg=eIO(kl((t-S[2])/1.6))*(1-eIO(kl((t-S[8])/1.4)));
  const mw=t*0.25, mx=Math.cos(mw)*4.2, mz=Math.sin(mw)*4.2;
  mond.position.set(mx,0.3,mz); mond.scale.setScalar(Math.max(.001,1-weg));
  mpm.opacity = (t>S[2] && t<S[2]+2.2) ? 0.9*(1-kl((t-S[2]-1.2)/1.0)) : 0;
  for(let i=0;i<MP;i++){ const d=mdir[i], s=.42+eIO(kl((t-S[2])/2))*3*d[3]; mpos[i*3]=mx+d[0]*s; mpos[i*3+1]=.3+d[1]*s; mpos[i*3+2]=mz+d[2]*s; } mpg.attributes.position.needsUpdate=true;
  erde.rotation.y=t*0.25;
  const dunkel = k>=2&&k<=3 ? eIO(kl((t-S[2])/1)) : 0; erdMat.emissiveIntensity=2.2*dunkel; sonne.intensity=mix(1.6,0.06,dunkel);
  const flutS = k>=4&&k<=5 ? 1 : 0, schrumpf=eIO(kl((t-S[4]-1.2)/1.5)); flut.material.opacity=0.2*flutS;
  flut.scale.set(1+0.16*(1-0.66*schrumpf),1,1); flut.rotation.y=-mw;
  const wack = k>=6&&k<=7 ? eIO(kl((t-S[6])/2.5)) : (k>7?1-eIO(kl((t-S[8])/1.5)):0);
  achse.rotation.z = 0.41 + wack*0.55*Math.sin(t*2.6); achse.rotation.x = wack*0.35*Math.cos(t*2.1);
  stab.material.opacity = k>=6&&k<=8 ? 0.9 : 0;
  if(k===7){ const h=(Math.sin(t*4)+1)/2; erdMat.color.setRGB(1+0.4*h,1-0.2*h,1-0.3*(1-h)); } else erdMat.color.setRGB(1,1,1);
  const shots=[[0,1.8,13,0,0,0],[mx*0.6,1.2,mz*0.6+5.5,mx,0.3,mz],[4,0.8,8.5,0,0,0],[7,0.6,-5,0,0,0],[0,6,8,0,0,0],[0,6.5,8.5,0,0,0],[3,1.4,8.5,0,0,0],[3.4,1.8,8.8,0,0,0],[0,2.2,13,0,0,0],[0,2.6,14,0,0,0]];
  const a=shots[Math.max(0,k-1)], b=shots[k], f=eIO(kl(lt/0.8));
  cam.position.set(mix(a[0],b[0],f),mix(a[1],b[1],f),mix(a[2],b[2],f)); cam.lookAt(mix(a[3],b[3],f),mix(a[4],b[4],f),mix(a[5],b[5],f));
  const kopf=document.getElementById('kopf'); kopf.innerHTML=KOPF[k]; kopf.style.transform=`scale(${(0.85+0.15*eIO(kl(lt/0.2))).toFixed(3)})`;
  const z=document.getElementById('zahl'); z.textContent=['','','1','1','2','2','3','3','',''][k]; z.style.opacity=(k>=2&&k<=7)?1:0;
  let j=-1; for(let i=0;i<Z.W.length;i++) if(t>=Z.W[i].t-0.02) j=i; const c=document.getElementById('kap');
  if(j<0||t>Z.W[Z.W.length-1].t+1.2) c.innerHTML=''; else { const w=Z.W[j]; c.innerHTML='<span style="color:'+(w.p?'#ffd23f':'#fff')+'">'+w.w.replace(/[,.?:]/g,'')+'</span>'; c.style.transform='scale('+(0.82+0.18*kl((t-w.t)/0.09)).toFixed(3)+')'; }
  r.render(sz,cam);
};
window.render(0); window.bereit=true;</script></body></html>'''
open(D+'/seite.html', 'w', encoding='utf-8').write(html.replace('__Z__', json.dumps(Z, ensure_ascii=False)))
print('seite.html gebaut')
