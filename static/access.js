const by=id=>document.getElementById(id);
let enrolling=false,busy=false;
window.addEventListener('pageshow',e=>{if(e.persisted)location.reload()});
async function send(action,data,done){
 if(busy)return;
 busy=true; by('error').textContent='';
 try{
  const r=await fetch('/auth/'+action,{method:'POST',headers:{'Content-Type':'application/json','X-Merrowgate':'1'},body:JSON.stringify(data)});
  if(r.status===429)throw Error('Too many attempts. Wait five minutes and start again.');
  if(!r.ok)throw Error(r.status===503?'Sign-in unavailable. Try later.':'Check your details and try again. If five minutes have passed, start again.');
  done(await r.json());
 }catch(e){by('error').textContent=e.message}
 finally{busy=false}
}
for(const id of ['logout','logout-all'])by(id)?.addEventListener('click',()=>send(id,{},()=>location.replace('/login')));
by('switch')?.addEventListener('click',()=>{
 if(busy)return;
 enrolling=!enrolling;by('start').reset();by('error').textContent='';
 by('heading').textContent=enrolling?'Create your account':'Sign in';
 by('switch').textContent=enrolling?'Back to sign in':'Set up first account';
 by('invitebox').hidden=!enrolling;by('invite').required=enrolling;
 by('password').autocomplete=enrolling?'new-password':'current-password';by('user').focus();
});
by('start')?.addEventListener('submit',e=>{
 e.preventDefault();
 send(enrolling?'enroll':'login',{username:by('user').value,password:by('password').value,invite:by('invite').value.trim()},d=>{
  by('start').reset();by('start').hidden=true;by('factor').hidden=false;
  if(enrolling){
   by('qr').src=d.qr;by('seed').textContent=new URL(d.provisioning_uri).searchParams.get('secret');
   by('setup').hidden=false;by('prompt').textContent='Six-digit authenticator code';
  }
  by('code').focus();
 });
});
by('factor')?.addEventListener('submit',e=>{
 e.preventDefault();
 send(enrolling?'confirm':'verify',{code:by('code').value.trim()},d=>{
  if(!enrolling){location.replace('/');return}
  by('factor').remove();by('backup').hidden=false;by('codes').textContent=d.recovery_codes.join('\n');by('backup').querySelector('h1').focus();
 });
});
