const options = [...document.querySelectorAll('.scenarios details')];
const paths = [...document.querySelectorAll('#tracks g')];
const labels = [...document.querySelectorAll('#keys g')];
function show(selected) {
  options.forEach((item, index) => {
    const current = selected === item;
    if (selected && !current) item.open = false;
    paths[index].classList.toggle('chosen', current);
    labels[index].classList.toggle('chosen', current);
  });
}
options.forEach(item => item.addEventListener('toggle', () => {
  if (item.open) show(item);
  else if (!options.some(other => other.open)) show(null);
}));
show(options.find(item => item.open));
