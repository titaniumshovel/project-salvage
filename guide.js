'use strict';

const photos = [
  {
    caption: 'Detached wheelhouse',
    file: 'images/wheelhouse.jpg',
    alt: 'Four dark window openings visible across a detached wheelhouse. A diver shines a light on the sand.'
  },
  {
    caption: 'Wheelhouse detail',
    file: 'images/detail.jpg',
    alt: 'Close view of openings 2, 3 and 4. A thin dark sliver at the far left may be the visible edge of 1.'
  },
  {
    caption: 'Net reel',
    file: 'images/net-reel.jpg',
    alt: 'A diver beside a detached reel with two large ends and a smaller plate between them.'
  }
];

const byId = id => document.getElementById(id);
let current = 0;
function move(step) {
  current = (current + step + photos.length) % photos.length;
  const photo = photos[current];
  byId('photo').src = photo.file;
  byId('photo').alt = photo.alt;
  byId('inspect').href = photo.file;
  byId('inspect').setAttribute('aria-label', 'Enlarge photograph · ' + photo.caption);
  const number = document.createElement('span');
  number.className = 'mono';
  number.textContent = '0' + (current + 1) + ' / 03';
  byId('view').replaceChildren(number, ' ' + photo.caption);
}

byId('prev').addEventListener('click', () => move(-1));
byId('next').addEventListener('click', () => move(1));
document.querySelector('.gallery').addEventListener('keydown', event => {
  if (event.altKey || event.metaKey || event.ctrlKey) return;
  if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
    event.preventDefault();
    move(event.key === 'ArrowLeft' ? -1 : 1);
  }
});

const viewer = byId('viewer');
function inspect(event) {
  if (!viewer.showModal || event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;
  event.preventDefault();
  const item = photos[Number(event.currentTarget.dataset.plate ?? current)];
  byId('large').src = item.file;
  byId('large').alt = item.alt;
  byId('plate-title').textContent = item.caption;
  byId('original').href = item.file;
  byId('viewer-credit').textContent = item === photos[0] ? 'Matthew Lawrence / NOAA, SBNMS' : 'NOAA / SBNMS';
  viewer.showModal();
}

for (const link of document.querySelectorAll('#inspect, .frame')) link.addEventListener('click', inspect);
byId('close').addEventListener('click', () => viewer.close());
viewer.addEventListener('click', event => {
  if (event.target !== viewer) return;
  const box = viewer.getBoundingClientRect();
  if (event.clientX < box.left || event.clientX > box.right ||
      event.clientY < box.top || event.clientY > box.bottom) viewer.close();
});
byId('labels').addEventListener('click', event => {
  const show = !byId('pair').classList.toggle('clean');
  event.currentTarget.setAttribute('aria-pressed', String(show));
  event.currentTarget.textContent = show ? 'Hide markings' : 'Show markings';
});
document.documentElement.classList.add('enhanced');
