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
  const welcome = document.querySelector('.welcome');
  if (!all && !welcome) return;
  const choice = params.get('decision') || '';
  const matches = (row, filter) => !filter || examples[row.slug][1] === filter;
  const rows = data.filter(row=>matches(row,all ? choice : ''));
  const count = document.querySelector('.intro p');
  count.textContent = data.length+' saved in this browser · 12 available reviews';
  document.querySelectorAll('.filters a').forEach(a=>{
    const filter = new URL(a.href).searchParams.get('decision') || '';
    a.textContent = (filter || 'All runs')+' '+data.filter(row=>matches(row,filter)).length;
    if(choice===filter) a.setAttribute('aria-current','true');
    else a.removeAttribute('aria-current');
  });
  if(!data.length) return;
  const list = all ? all.querySelector('.ledger') : welcome;
  list.className='ledger';
  list.innerHTML='<div class="line"><h2>'+(all?'Saved runs':'Recent reviews')+'</h2><a href="history.html">All reviews</a></div>';
  if (!rows.length) list.append('No matching reviews.');
  for (const row of rows.slice(0,all ? rows.length : 5)) {
    const [title,decision,html] = examples[row.slug];
    const a=document.createElement('a');
    a.href='history.html?run='+row.time;
    a.className='entry';
    a.innerHTML='<span><b>'+title+'</b><time>'+new Date(row.time).toISOString().slice(0,16).replace('T',' · ')+' UTC</time></span><span class="tag '+decision.toLowerCase()+'">'+decision+'</span>';
    list.append(a);
    if (all && String(row.time)===params.get('run')) {
      list.insertAdjacentHTML('afterbegin',html);
      list.querySelector('#decision').focus();
    }
  }
}
window.addEventListener('pageshow',draw);
