'use strict';
const $ = id => document.getElementById(id);
const form = $('config');
let current = null;
const make = (tag,text) => {const el=document.createElement(tag);el.textContent=text;return el;};
async function api(path,method='GET',data){
  const options={method};
  if(data!==undefined){options.headers={'Content-Type':'application/json'};options.body=JSON.stringify(data);}
  const response=await fetch(path,options);const body=await response.json();
  if(!response.ok)throw new Error(body.error||'Request failed');return body;
}
function config(){const data={};for(const el of form.elements){if(!el.name)continue;data[el.name]=el.type==='checkbox'?el.checked:el.type==='number'?Number(el.value):el.value;}return data;}
async function action(task){$('status').textContent='Working…';const buttons=[...form.querySelectorAll('button')];buttons.forEach(b=>b.disabled=true);try{await task();$('status').textContent='Completed successfully.';}catch(e){$('status').textContent=e.message;}finally{buttons.forEach(b=>b.disabled=false);$('export').disabled=$('csv').disabled=!current;}}
function render(result){current=result;$('metrics').replaceChildren();for(const [label,value] of Object.entries({'Completed':result.completed,'Dropped':result.dropped,'Pending':result.pending,'Throughput / tick':result.throughput,'P95 latency (ticks)':result.p95,'Worker utilization %':result.cpu,'Database utilization %':result.database,'Cache hits':result.cache_hits})){const card=make('div','');card.className='metric';card.append(make('span',label),make('strong',value));$('metrics').append(card);}
$('tips').replaceChildren(...result.recommendations.map(t=>make('li',t)));$('tick').max=result.timeline.length;$('tick').value=1;$('tick').disabled=false;inspect();draw();$('export').disabled=$('csv').disabled=false;}
function inspect(){if(!current)return;const r=current.timeline[Number($('tick').value)-1];$('inspection').textContent=`Tick ${r.tick}: ${r.arrivals} incoming, ${r.completed} completed, ${r.queued} queued, ${r.dropped} dropped, ${r.workers} workers.`;}
function draw(){if(!current)return;const canvas=$('chart'),ctx=canvas.getContext('2d'),rows=current.timeline,w=canvas.width,h=canvas.height;ctx.clearRect(0,0,w,h);const max=Math.max(1,...rows.flatMap(r=>[r.arrivals,r.completed,r.queued]));ctx.font='13px system-ui';for(let i=0;i<=4;i++){const y=20+(h-45)*i/4;ctx.strokeStyle='#34445b';ctx.beginPath();ctx.moveTo(48,y);ctx.lineTo(w-15,y);ctx.stroke();ctx.fillStyle='#a9bad0';ctx.fillText(Math.round(max*(1-i/4)),5,y+4);}for(const [key,color] of [['arrivals','#83aaff'],['completed','#68dcc6'],['queued','#f9b86d']]){ctx.strokeStyle=color;ctx.lineWidth=3;ctx.beginPath();rows.forEach((r,i)=>{const x=48+i*(w-65)/Math.max(1,rows.length-1),y=20+(h-45)*(1-r[key]/max);if(i)ctx.lineTo(x,y);else ctx.moveTo(x,y);});ctx.stroke();}}
async function history(){const rows=await api('/api/history');$('history').replaceChildren();if(!rows.length){$('history').append(make('p','No saved experiments.'));return;}for(const r of rows){const line=make('div','');line.className='history-row';const load=make('button','Load'),del=make('button','Delete');load.onclick=()=>action(async()=>render(await api('/api/history/'+r.id)));del.onclick=()=>action(async()=>{await api('/api/history/'+r.id,'DELETE');await history();});line.append(make('span',`Experiment ${r.id} · ${r.created} UTC`),load,del);$('history').append(line);}}
form.addEventListener('submit',e=>{e.preventDefault();action(async()=>{render(await api('/api/run','POST',config()));await history();});});
$('compare').onclick=()=>{if(!form.reportValidity())return;action(async()=>{const results=await api('/api/compare','POST',config());$('comparison').replaceChildren();for(const [name,r] of Object.entries(results)){const tr=make('tr','');for(const v of [name,r.completed,r.dropped,r.pending,r.p95,r.worker_ticks])tr.append(make('td',v));$('comparison').append(tr);}render(results.Baseline);});};
$('tick').oninput=inspect;$('refresh').onclick=()=>action(history);
function download(name,content,type){const url=URL.createObjectURL(new Blob([content],{type}));const a=make('a','');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
$('export').onclick=()=>{if(current)download('performance.json',JSON.stringify(current,null,2),'application/json');};
$('csv').onclick=()=>{if(current){const keys=Object.keys(current.timeline[0]);download('timeline.csv',[keys.join(','),...current.timeline.map(r=>keys.map(k=>r[k]).join(','))].join('\n'),'text/csv');}};
for(const button of document.querySelectorAll('[data-preset]'))button.onclick=()=>{const p=button.dataset.preset;form.elements.pattern.value=p;form.elements.traffic.value=p==='burst'?60:p==='ramp'?100:15;};
history().catch(e=>{$('status').textContent=e.message;});
