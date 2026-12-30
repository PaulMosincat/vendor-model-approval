const el = id => document.getElementById(id);
let pending = false;
let expiry;
function erase() {
  el('replace').reset();
  el('codes').textContent = '';
  el('result').hidden = true;
}
function expire(ms) {
  clearTimeout(expiry);
  expiry = setTimeout(() => { erase(); location.replace('/security'); }, ms);
}
window.addEventListener('pagehide', erase);
window.addEventListener('pageshow', e => { if(e.persisted) location.reload(); });
expire(15*60*1000);
async function statusCheck() {
  try {
    const response = await fetch('/auth/security', {cache:'no-store'});
    if(response.status===401 || response.redirected) {location.replace('/login');return;}
    if(!response.ok) throw Error();
    const info = await response.json();
    el('remaining').textContent = info.remaining + ' of 8';
    el('sessions').textContent = info.sessions;
    el('begin').disabled = false;
  } catch { el('message').textContent='Could not load security settings. Reload to try again.'; }
}
statusCheck();
el('begin').onclick = () => {
  el('begin').hidden=true;
  el('replace').hidden=false;
  el('pw').focus();
};
el('cancel').onclick = () => {
  el('replace').reset();
  el('replace').hidden=true;
  el('begin').hidden=false;
  el('message').textContent='';
  el('begin').focus();
};
el('replace').onsubmit = async event => {
  event.preventDefault();
  if(pending) return;
  pending=true;
  el('generate').disabled=el('cancel').disabled=true;
  el('message').textContent='Verifying…';
  try {
    const response=await fetch('/auth/recovery/replace',{
      method:'POST',headers:{'Content-Type':'application/json','X-Merrowgate':'1'},
      body:JSON.stringify({password:el('pw').value,code:el('otp').value,confirm:el('agree').checked})
    });
    if(response.status===401 || response.redirected) {location.replace('/login');return;}
    if(response.status===429) {el('message').textContent='Too many attempts. Wait five minutes before trying again.';return;}
    if(response.status===403) {el('message').textContent='Check your Merrowgate password and use a new number from your authenticator.';return;}
    if(!response.ok) throw Error();
    const result=await response.json();
    if(result.recovery_codes?.length!==8) throw Error();
    el('settings').hidden=true;
    el('message').textContent='';
    el('codes').textContent=result.recovery_codes.join('\n');
    el('result').hidden=false;
    el('title').focus();
    expire(600000);
  } catch { el('message').textContent='Replacement could not be confirmed. Keep your authenticator and generate a fresh set when reconnected.'; }
  finally {
    pending=false;
    el('replace').reset();
    el('generate').disabled=el('cancel').disabled=false;
  }
};
el('select').onclick = () => {
  const range=document.createRange();
  range.selectNodeContents(el('codes'));
  const selection=window.getSelection();
  selection.removeAllRanges();
  selection.addRange(range);
};
el('saved').onchange=()=>{el('finish').disabled=!el('saved').checked;};
el('finish').onclick=()=>{erase();location.replace('/security');};
