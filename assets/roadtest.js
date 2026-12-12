'use strict';

for (const figure of document.querySelectorAll('.tracebox')) {
  const svg = figure.querySelector('svg');
  const controls = figure.querySelector('.scrub');
  const slider = controls.querySelector('input');
  const output = controls.querySelector('output');
  const points = Array.from(svg.querySelectorAll('.dot'));
  const rows = figure.querySelectorAll('tbody tr');
  if (!points.length || points.length !== rows.length) continue;
  const positions = points.map(point => {
    const {e, f} = point.transform.baseVal.getItem(0).matrix;
    return {x:e, y:f};
  });
  let selected = -1;
  function show(index) {
    if (selected === index) return;
    if (selected >= 0) points[selected].classList.remove('current');
    selected = index;
    points[index].classList.add('current');
    slider.value = String(index);
    const value = Array.from(rows[index].cells, cell => cell.textContent).join(' · ');
    output.textContent = value;
    slider.setAttribute('aria-valuetext', value);
  }
  function inspect(event) {
    const matrix = svg.getScreenCTM();
    if (!matrix) return;
    const cursor = new DOMPoint(event.clientX,event.clientY).matrixTransform(matrix.inverse());
    // Pick an actual reading, including the correct series when time ranges overlap.
    let nearest = 0;
    let distance = Infinity;
    positions.forEach(({x, y}, index) => {
      const current = ((x-cursor.x)*matrix.a)**2 + ((y-cursor.y)*matrix.d)**2;
      if (current < distance) {
        distance = current;
        nearest = index;
      }
    });
    show(nearest);
  }
  svg.addEventListener('pointermove', inspect);
  svg.addEventListener('pointerdown', inspect);
  slider.addEventListener('input', () => show(slider.valueAsNumber));
  controls.hidden = false;
  show(Number(figure.dataset.initial));
}
