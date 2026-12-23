'use strict';

(() => {
  const byId = id => document.getElementById(id);
  const photo = byId('photo');
  const inspect = byId('inspect');
  const view = byId('view');
  const credit = view.querySelector('.credit');
  const viewer = byId('viewer');
  const buttons = [...document.querySelectorAll('[data-photo]')];
  const noaa = 'NOAA / Stellwagen Bank NMS';
  const noaaLink = 'https://stellwagen.noaa.gov/maritime/unidentified-trawler.html';
  const heather = '© Heather Knowles';
  const photos = [
    {caption: byId('caption').textContent, file: photo.getAttribute('src'), alt: photo.alt, by: credit.textContent, source: credit.href},
    {caption: 'Window detail', file: 'images/detail.jpg', by: noaa, source: noaaLink,
      alt: 'Three clear window openings and a thin sliver along the far left curve.'},
    {caption: 'K64 · Rounded opening', file: 'dives/photos/K64.jpg', by: heather, source: 'dives/index.html#openings',
      alt: 'Green light beyond a tall curved rim on the right and a torn edge on the left.'},
    {caption: 'K61 · From the helm', file: 'dives/photos/K61.jpg', by: heather, source: 'dives/index.html#openings',
      alt: 'The helm and controls inside a near rim, with a second tall opening beyond the diagonal support.'},
    {caption: 'K71 · Reel divider', by: heather},
    {caption: 'K39 · Coil at the sill', by: heather},
    {caption: 'Detached net reel', by: noaa}
  ];
  let current = 0;

  function choose(index) {
    current = (index + buttons.length) % buttons.length;
    const item = photos[current];
    photo.src = item.file;
    photo.alt = item.alt;
    inspect.href = item.file;
    inspect.setAttribute('aria-label', 'Enlarge photograph · ' + item.caption);
    byId('caption').textContent = item.caption;
    credit.textContent = item.by;
    credit.href = item.source;
    buttons.forEach((button, n) => button.setAttribute('aria-pressed', String(n === current)));
    photo.classList.remove('changing');
    requestAnimationFrame(() => photo.classList.add('changing'));
  }

  for (const button of buttons) {
    button.addEventListener('click', () => choose(Number(button.dataset.photo)));
  }
  byId('prev').addEventListener('click', () => choose(current - 1));
  byId('next').addEventListener('click', () => choose(current + 1));
  document.querySelector('.gallery').addEventListener('keydown', event => {
    if (event.metaKey || event.ctrlKey || event.altKey) return;
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    choose(current + (event.key === 'ArrowLeft' ? -1 : 1));
    if (buttons.includes(event.target)) buttons[current].focus();
  });

  if (typeof viewer.showModal === 'function') {
    for (const link of document.querySelectorAll('#inspect,[data-plate]')) {
      link.addEventListener('click', event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        const item = photos[link === inspect ? current : Number(link.dataset.plate)];
        byId('large').src = link.href;
        byId('large').alt = link.querySelector('img').alt;
        byId('original').href = link.href;
        byId('plate-title').textContent = item.caption;
        byId('viewer-credit').textContent = item.by;
        viewer.showModal();
      });
    }
    byId('close').addEventListener('click', () => viewer.close());
    viewer.addEventListener('click', event => {
      if (event.target === viewer) viewer.close();
    });
  }

  const labels = byId('labels');
  labels.addEventListener('click', () => {
    const hidden = byId('pair').classList.toggle('clean');
    labels.textContent = hidden ? 'Show markings' : 'Hide markings';
    labels.setAttribute('aria-pressed', String(!hidden));
  });

  // A saved guide link may point inside one or two collapsed sections.
  function reveal(hash) {
    const target = byId(hash === '#evidence' ? 'windows' : hash.slice(1));
    if (!target) return;
    let opened = false;
    for (let el = target; el; el = el.parentElement) {
      if (el.tagName === 'DETAILS' && !el.open) {
        el.open = true;
        opened = true;
      }
    }
    if (opened) requestAnimationFrame(() => target.scrollIntoView({block: 'start'}));
  }
  const prompts = {
    boat: 'Which boat does it remind you of? Include the port, a rough date and where you saw the photo or refit record.',
    reel: 'In K71, what suggests how the reel was used? A maker, drawing or similar example would help.',
    cord: 'In K39, what can you see at either end of the cord?',
    footage: 'Which part of the wreck is visible? Include a date, filename or video timestamp if you can.'
  };
  const message = byId('clue');
  const fallback = message.placeholder;
  // Bring only a validated public reference to the form. Visitors write and send their own text.
  const frame = new URLSearchParams(location.search).get('frame');
  if (frame && location.hash === '#contact' && !message.value) {
    const allowed = 'K01 K04 K06 K08 K11 K14 K15 K20 K34 K39 K42 K48 K50 K52 K60 K61 K62 K64 K67 K71 K74 K85'.split(' ');
    let reference = '';
    if (allowed.includes(frame)) reference = 'Photo ' + frame + ' (Heather Knowles)';
    if (/^t=\d{1,3}(?:\.\d{1,2})?$/.test(frame) && Number(frame.slice(2)) <= 185.7) {
      const t = Number(frame.slice(2));
      reference = 'Public 2009 dive film, about ' + Math.floor(t / 60) + ':' +
        (t % 60).toFixed(2).padStart(5, '0');
    }
    if (reference) message.value = reference + '\n\n';
  }
  for (const link of document.querySelectorAll('a[href^="#"]')) {
    link.addEventListener('click', () => {
      if (link.hash === '#contact') message.placeholder = prompts[link.dataset.topic] || fallback;
      reveal(link.hash);
    });
  }
  window.addEventListener('hashchange', () => reveal(location.hash));
  reveal(location.hash);
  document.documentElement.classList.add('enhanced');
})();
