const params = new URLSearchParams(location.search);
const known = slug => Object.hasOwn(examples,slug);
const queue = document.querySelector('#choice');
if (queue && known(params.get('case'))) queue.value = params.get('case');
const key = 'merrowgate:examples:1';
function runs() {
  try {
    return JSON.parse(localStorage.getItem(key) || '[]').filter(row =>
      known(row.slug) && Number.isSafeInteger(row.time) && row.time > 0 && row.time <= Date.now());
  } catch { return []; }
}
function saveExample(slug) {
  try {
    localStorage.setItem(key, JSON.stringify([{slug,time:Date.now()}, ...runs()]));
    document.querySelector('.outcome').insertAdjacentHTML('beforeend','<a href="history.html">View saved reviews</a>');
  } catch {
    document.querySelector('.outcome').append('Browser storage unavailable. This review was not saved.');
  }
}
function draw() {
  const data = runs();
  const all = document.querySelector('.archive');
  const welcome = document.querySelector('.home .ledger');
  if (!all && !welcome) return;
  const choice = params.get('decision') || '';
  const matches = (row, filter) => !filter || examples[row.slug][1] === filter;
  const rows = data.filter(row=>matches(row,all ? choice : ''));
  const count = document.querySelector('.intro p');
  count.textContent = (data.length ? data.length+' saved in this browser' : 'No saved reviews yet')+' · 12 available reviews';
  document.querySelectorAll('.filters a').forEach(a=>{
    const filter = new URL(a.href).searchParams.get('decision') || '';
    a.textContent = (filter || 'All runs')+' '+data.filter(row=>matches(row,filter)).length;
    if(choice===filter) a.setAttribute('aria-current','true');
    else a.removeAttribute('aria-current');
  });
  if (!all && data.length) {
    const latest = data[0];
    const [,decision,html] = examples[latest.slug];
    const source = new DOMParser().parseFromString(html, 'text/html');
    const panel = document.querySelector('.home .welcome, .home .spotlight');
    panel.className = 'spotlight ' + decision.toLowerCase();
    panel.innerHTML = '<div class="snapshot"><span>Latest review · '+new Date(latest.time).toISOString().slice(0,16).replace('T',' · ')+' UTC</span><a href="history.html?run='+latest.time+'">Open saved review →</a></div>';
    for (const part of ['.gates','#why','#next-action','.gate-help']) {
      panel.append(source.querySelector(part));
    }
    const summary = document.querySelector('.summary');
    summary.hidden = false;
    for (const link of summary.querySelectorAll('a')) {
      const filter = new URL(link.href).searchParams.get('decision');
      link.querySelector('strong').textContent = data.filter(row=>matches(row,filter)).length;
    }
  }
  if (all) {
    const records = all.querySelector('.records');
    records.replaceChildren();
    all.querySelector('.first-run').hidden = data.length > 0;
    all.querySelector('.no-results').hidden = !data.length || !!rows.length;
    const detail = document.getElementById('saved-detail');
    detail.replaceChildren();
    for (const row of rows) {
      const [title,decision,html] = examples[row.slug];
      const stamp = new Date(row.time).toISOString();
      const link = document.createElement('a');
      link.href = 'history.html?run='+row.time+(choice?'&decision='+encodeURIComponent(choice):'');
      link.className = 'entry';
      link.innerHTML = '<b>'+title+'</b><time datetime="'+stamp+'">'+stamp.slice(0,19).replace('T',' · ')+' UTC</time><span class="tag '+decision.toLowerCase()+'">'+decision+'</span><span class="open-run">Open →</span>';
      records.append(link);
      if (String(row.time) === params.get('run')) {
        link.setAttribute('aria-current','true');
        detail.innerHTML = '<div class="snapshot">Saved review · '+stamp.slice(0,19).replace('T',' · ')+' UTC<a href="history.html'+(choice?'?decision='+encodeURIComponent(choice):'')+'">Back to history</a></div>'+html;
        detail.querySelector('#decision').focus();
      }
    }
    if (params.has('run') && !detail.childElementCount) detail.textContent = 'This review is unavailable in this browser or filter.';
    return;
  }
  if (!data.length) return;
  const list = welcome;
  list.className='ledger';
  list.innerHTML='<div class="line"><h2>Recent reviews</h2><a href="history.html">All reviews</a></div>';
  if (!rows.length) list.append('No matching reviews.');
  for (const row of rows.slice(0,5)) {
    const [title,decision,html] = examples[row.slug];
    const a=document.createElement('a');
    a.href='history.html?run='+row.time;
    a.className='entry';
    a.innerHTML='<span><b>'+title+'</b><time>'+new Date(row.time).toISOString().slice(0,16).replace('T',' · ')+' UTC</time></span><span class="tag '+decision.toLowerCase()+'">'+decision+'</span>';
    list.append(a);
  }
}
window.addEventListener("pageshow",draw);
