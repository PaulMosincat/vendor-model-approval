const el = id => document.getElementById(id);
const choice = el('choice');
let generation = 0;
function reset() {
  generation++;
  el('result').replaceChildren();
  el('notice').textContent = '';
  const current = choice.selectedOptions[0];
  el('name').textContent = current.text;
  for (const key of ['batch','baseline','requested','limit']) {
    el(key).textContent = current.dataset[key];
  }
}
choice.addEventListener('input', reset);
choice.addEventListener('keydown', event => {
  if (choice.size > 1 && event.key === 'Enter') {
    event.preventDefault();
    el('run').click();
  }
});
window.addEventListener('pageshow', reset);
reset();
el('run').addEventListener('click', async () => {
  reset();
  const ticket = generation;
  const slug = choice.value;
  el('notice').textContent = 'Checking the selected example…';
  try {
    const response = await fetch('/preview/' + encodeURIComponent(slug), {
      method: 'POST', headers: {'Content-Type': 'application/json', 'X-Merrowgate': '1'},
      body: '{}', signal: AbortSignal.timeout(10000)
    });
    if (response.redirected || response.status === 401) return location.replace('/login');
    if (!response.ok) throw Error();
    document.dispatchEvent(new Event('review-saved'));
    const html = await response.text();
    if (ticket !== generation || slug !== choice.value) return;
    const doc = new DOMParser().parseFromString(html, 'text/html');
    const result = doc.querySelector('.outcome');
    if (result?.dataset.slug !== slug || !result.dataset.run || !result.querySelector('#decision')) throw Error();
    el('result').replaceChildren(result);
    el('notice').textContent = '';
    el('decision').focus();
  } catch {
    if (ticket === generation) el('notice').textContent = 'Comparison unavailable. Try again.';
  }
});
const compact = matchMedia('(max-width:900px)');
function resizeQueue() { choice.size = compact.matches ? 1 : 12; }
compact.addEventListener('change', resizeQueue);
resizeQueue();
