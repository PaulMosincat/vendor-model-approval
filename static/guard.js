window.addEventListener('pageshow', e=>{if(e.persisted)location.reload()});
async function checkSession(){
  if(document.hidden)return;
  try{
    const r=await fetch('/auth/profile',{cache:'no-store'});
    if(!r.ok) location.replace('/login');
  }catch{location.replace('/login')}
}
// Do not poll the profile endpoint: each request extends the idle timer.
let timeout;
function expire(){clearTimeout(timeout);timeout=setTimeout(()=>location.replace('/login'),900000)}
expire();
document.addEventListener('visibilitychange',()=>{if(!document.hidden)checkSession()});
