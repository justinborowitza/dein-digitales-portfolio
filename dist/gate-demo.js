(() => {
  const root = document.querySelector('#gate-demo');
  if (!root) return;
  const views = [...root.querySelectorAll('[data-view]')];
  const status = root.querySelector('.gate-message');
  const arrival = root.querySelector('#gate-arrival');
  const departure = root.querySelector('#gate-departure');
  const entries = [];
  const normalize = value => value.toLocaleLowerCase('de-DE').replace(/\s+/gu, '');
  function show(name) {
    views.forEach(view => { view.hidden = view.dataset.view !== name; });
    status.textContent = '';
    const heading = root.querySelector(`[data-view="${name}"] h3`);
    if (heading) { heading.tabIndex = -1; heading.focus(); }
  }
  root.querySelectorAll('[data-open]').forEach(button => button.addEventListener('click', () => show(button.dataset.open)));
  root.querySelectorAll('[data-back]').forEach(button => button.addEventListener('click', () => show('home')));
  root.querySelectorAll('[data-type]').forEach(button => button.addEventListener('click', () => {
    root.querySelectorAll('[data-type]').forEach(item => { const selected = item === button; item.classList.toggle('selected', selected); item.setAttribute('aria-pressed', String(selected)); });
    root.querySelector('.gate-vehicle').hidden = button.dataset.type !== 'vehicle';
  }));
  function result(title, text) {
    root.querySelector('#gate-result-title').textContent = title;
    root.querySelector('#gate-result-text').textContent = text;
    show('result');
  }
  arrival.addEventListener('submit', event => {
    event.preventDefault();
    const data = new FormData(arrival);
    const name = normalize(data.get('name')); const company = normalize(data.get('company'));
    if (!name || !company) { status.textContent = 'Bitte Name und Firma eingeben.'; return; }
    if (entries.some(entry => entry.name === name && entry.company === company)) { status.textContent = 'Für diese Angaben besteht bereits eine Anmeldung.'; return; }
    entries.push({name, company}); arrival.reset();
    result('Anmeldung vorgemerkt', 'Die Demo hat den Besuch für diese Sitzung lokal vorgemerkt.');
  });
  departure.addEventListener('submit', event => {
    event.preventDefault();
    const data = new FormData(departure);
    const name = normalize(data.get('name')); const company = normalize(data.get('company'));
    const index = entries.findIndex(entry => entry.name === name && entry.company === company);
    if (index < 0 || !name || !company) { status.textContent = 'Kein aktiver Besuch gefunden. Prüfe Name und Firma oder melde dich zuerst an.'; return; }
    entries.splice(index, 1); departure.reset();
    result('Abmeldung erfolgreich', 'Der Besuch wurde in dieser Demo abgemeldet.');
  });
})();
