if (document.getElementById('credentials')) window.addEventListener('pageshow', event => {
  if (event.persisted) location.reload();
});

function accountFlow() {
  const find = id => document.getElementById(id);
  const credentials = find('credentials');
  const factor = find('factor');
  const enrolling = credentials?.dataset.action === 'enroll';
  const code = find('code');
  const error = find('error');
  let recovery = false;

  async function send(action, data, success) {
    const buttons = document.querySelectorAll('#access button');
    buttons.forEach(button => button.disabled = true);
    error.textContent = '';
    try {
      const response = await fetch('/auth/' + action, {
        method: 'POST', headers: {'Content-Type': 'application/json', 'X-Merrowgate': '1'},
        body: JSON.stringify(data), signal: AbortSignal.timeout(15000)
      });
      const result = await response.json();
      if (response.ok) success(result);
      else if (response.status === 429) error.textContent = 'Too many attempts. Try again in five minutes.';
      else error.textContent = result.error + (factor && !factor.hidden ? ' Check your code or start over.' : '');
    } catch {
      error.textContent = 'Could not confirm the request. Check your connection and sign in again.';
    } finally {
      buttons.forEach(button => button.disabled = false);
    }
  }

  function show(section, title) {
    const heading = document.querySelector('h1');
    heading.textContent = title;
    document.title = title + ' · Merrowgate';
    section.hidden = false;
    heading.focus();
  }

  credentials?.addEventListener('submit', event => {
    event.preventDefault();
    const password = find('password').value;
    find('password').value = '';
    const data = {username: find('username').value, password};
    if (enrolling) {
      data.invite = find('invite').value;
      find('invite').value = '';
    }
    send(credentials.dataset.action, data, result => {
      credentials.hidden = true;
      if (enrolling) {
        find('seed').textContent = new URL(result.provisioning_uri).searchParams.get('secret');
        find('qr').src = result.qr;
        setTimeout(() => { if (factor.isConnected) location.replace('/signup'); }, 300000);
      }
      show(factor, enrolling ? 'Connect your authenticator' : 'Verify your sign-in');
    });
  });

  window.addEventListener('pagehide', () => {
    find('backup')?.remove();
    factor?.remove();
    credentials?.reset();
  });

  const toggle = find('switch');
  const originalHint = find('hint')?.textContent;
  toggle?.addEventListener('click', () => {
    recovery = !recovery;
    code.value = error.textContent = '';
    code.inputMode = recovery ? 'text' : 'numeric';
    code.pattern = recovery ? '[0-7]-[0-9a-f]{32}' : '[0-9]{6}';
    code.labels[0].textContent = recovery ? 'Recovery code' : 'Authenticator code';
    find('hint').textContent = recovery
      ? 'Paste one unused code, including the dash. This signs out your other sessions and cancels pending sign-ins.'
      : originalHint;
    toggle.textContent = recovery ? 'Use an authenticator code' : 'Use a recovery code';
    code.focus();
  });

  factor?.addEventListener('submit', event => {
    event.preventDefault();
    const value = code.value;
    code.value = '';
    send(enrolling ? 'confirm' : 'verify', {code: value}, result => {
      if (!enrolling) return location.replace('/reviews');
      factor.remove();
      for (const value of result.recovery_codes) {
        const item = document.createElement('li');
        item.textContent = value;
        document.querySelector('#backup ol').append(item);
      }
      setTimeout(() => location.replace('/profile'), 600000);
      show(find('backup'), 'Save your recovery codes');
    });
  });

  for (const [id, action] of [['logout', 'logout'], ['all', 'logout-all']]) {
    find(id)?.addEventListener('click', () => send(action, {}, () => location.replace('/login')));
  }
}
if (document.getElementById('access')) accountFlow();
