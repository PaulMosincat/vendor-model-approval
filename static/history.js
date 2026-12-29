const lookup = document.getElementById('lookup');
function filterHistory() {
  const items = document.querySelectorAll('.records .entry');
  lookup.parentElement.hidden = !items.length;
  if (!items.length) return;
  const query = lookup.value.toLowerCase().trim();
  let shown = 0;
  for (const item of items) {
    item.hidden = !item.querySelector('b').textContent.toLowerCase().includes(query);
    if (!item.hidden) shown++;
  }
  document.querySelector('.no-results').hidden = shown > 0;
  document.getElementById('matches').textContent = shown+' of '+items.length+' shown · Newest first · UTC';
}
lookup.addEventListener('input',filterHistory);
window.addEventListener('pageshow',filterHistory);
