const fs=require('fs'),{chromium}=require('playwright');
const R='/home/user/Norwegian/redaksjonen';
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const inl=s=>esc(s).replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>');
function episode(md){
  const L=md.split('\n'),h={};let i=0;
  for(;i<L.length&&L[i].startsWith('@');i++){const m=L[i].match(/^@(\w+)\s+(.*)/);h[m[1]]=m[2];}
  let o=`<section class="ep"><h2>${h.ep}. ${inl(h.title)}</h2><table class="meta">`+
   [['장소','place'],['말하기 기술','skill'],['생활 장면','daily'],['수준','level']].map(([k,v])=>`<tr><th>${k}</th><td>${inl(h[v])}</td></tr>`).join('')+
   `</table><p class="sum">${inl(h.summary)}</p>`;
  let turns=0;
  for(;i<L.length;i++){
    let l=L[i],m;
    if(!l.trim()||l==='---'||l.startsWith('> '))continue;
    if(m=l.match(/^(\d+)\. \*\*([A-ZÆØÅÉ -]+)\*\*: (.*)/)){
      if(!/^\s+\S/.test(L[i+1]))throw Error('no translation: '+l);
      o+=`<div class="turn"><span class="n">${m[1]}</span><div><div><b class="sp">${m[2]}</b> ${inl(m[3])}</div><div class="ko">${inl(L[++i].trim())}</div></div></div>`;turns++;
    }else if(l.startsWith('@expressions'))o+='<h3>핵심 표현</h3>';
    else if(l.startsWith('## '))o+=`<h3>${inl(l.slice(3))}</h3>`;
    else if(l.startsWith('|')){
      const rows=[];for(;i<L.length&&L[i].startsWith('|');i++)rows.push(L[i]);i--;
      o+='<table class="ex">'+rows.filter(r=>!/^\|[-| :]+\|$/.test(r)).map((r,k)=>{const t=k?'td':'th';return '<tr>'+r.split('|').slice(1,-1).map(c=>`<${t}>${inl(c.trim())}</${t}>`).join('')+'</tr>'}).join('')+'</table>';
    }else if(/^(- |\d+\. )/.test(l)){
      const tag=l.startsWith('- ')?'ul':'ol',re=tag==='ul'?/^- /:/^\d+\. /;o+=`<${tag}>`;
      for(;i<L.length&&re.test(L[i]);i++)o+=`<li>${inl(L[i].replace(re,''))}</li>`;i--;o+=`</${tag}>`;
    }else o+=`<p>${inl(l)}</p>`;
  }
  return {h,turns,html:o+'</section>'};
}
const css=`body{font-family:'Noto Sans','Noto Sans CJK KR',sans-serif;font-size:10.5pt;line-height:1.45;color:#1a1a1a;word-break:keep-all}
h1{font-size:28pt;margin:30mm 0 2mm}h2{font-size:17pt;border-bottom:2px solid #1f4e79;color:#1f4e79;margin:0 0 8px}
h3{font-size:11.5pt;color:#1f4e79;margin:14px 0 6px;break-after:avoid}.ep,.toc{break-before:page}
.turn{display:flex;gap:8px;margin:0 0 5px;break-inside:avoid}.n{width:22px;flex:none;text-align:right;color:#999;font-size:8.5pt;padding-top:2px}
.sp{font-size:8.5pt;color:#1f4e79;letter-spacing:.3px;margin-right:4px}.ko{color:#666;font-size:9.5pt}
table{border-collapse:collapse;width:100%}tr{break-inside:avoid}th,td{text-align:left;vertical-align:top;padding:2px 6px}
.ex th,.ex td{border-bottom:1px solid #ddd}.meta{font-size:9.5pt}.meta th{width:80px;color:#666;font-weight:500}
.sum{background:#f2f6fa;padding:7px 10px}code{font-family:inherit;background:#f1f1f1;padding:0 3px;border-radius:3px}
.toc td{border-bottom:1px solid #ddd;padding:5px 6px}.note{color:#666;margin-top:20mm}`;
(async()=>{
  const b=await chromium.launch(),p=await b.newPage();
  for(let s=1;s<=6;s++){
    const eps=[...Array(12)].map((_,k)=>episode(fs.readFileSync(`${R}/s${s}/ep${String(k+1).padStart(2,'0')}.md`,'utf8')));
    const season=eps[0].h.season.replace(/^\d+ — /,'');
    const html=`<!doctype html><html lang="nb"><meta charset="utf-8"><title>Redaksjonen 시즌 ${s}</title><style>${css}</style>
<h1>Redaksjonen</h1><h2>시즌 ${s} — ${season}</h2><p>크발비크의 지역 라디오 · 노르웨이어(보크몰) 대화문 12화 · 한국어 번역</p><p class="note">방송국·도시·기관·인물·수치는 모두 허구입니다. 제도·법률 묘사는 극에 맞게 단순화한 것입니다.</p>
<div class="toc"><h3>차례</h3><table>${eps.map(e=>`<tr><td>${e.h.ep}</td><td>${inl(e.h.title)}</td><td>${e.h.level}</td></tr>`).join('')}</table></div>${eps.map(e=>e.html).join('')}</html>`;
    await p.setContent(html.replace(/<span class="n">/g,'<span class="n">'),{waitUntil:'load'});
    await p.evaluate(()=>document.fonts.ready);
    await p.pdf({path:`${R}/pdf/Redaksjonen-시즌${s}.pdf`,format:'A4',margin:{top:'16mm',bottom:'18mm',left:'16mm',right:'16mm'},printBackground:true,outline:true,tagged:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
      footerTemplate:`<div style="width:100%;text-align:center;font-size:8px;color:#888;font-family:'Noto Sans CJK KR'">Redaksjonen 시즌 ${s} · <span class="pageNumber"></span> / <span class="totalPages"></span></div>`});
    console.log(s,eps.reduce((a,e)=>a+e.turns,0),'turns');
  }
  await b.close();
})();
