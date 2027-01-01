(() => {
  let timeout;
  function resetDeadline() {
    clearTimeout(timeout);
    timeout = setTimeout(() => location.replace('/login'), 900000);
  }
  // Polling the profile would keep an idle server session alive.
  window.addEventListener('pageshow', event => {
    if (event.persisted) location.reload();
  });
  document.addEventListener('review-saved', resetDeadline);
  document.addEventListener('visibilitychange', async () => {
    if (document.hidden) return;
    try {
      const response = await fetch('/auth/profile', {cache: 'no-store'});
      if (!response.ok) return location.replace('/login');
      resetDeadline();
    } catch {
      location.replace('/login');
    }
  });
  resetDeadline();
})();
