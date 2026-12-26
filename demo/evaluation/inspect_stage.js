/* 화면에 그린 글자의 자리를 모아 겹치거나 화면을 벗어난 글자를 찾는다. tests/test_evaluation.py가 녹화용 화면 안에서 실행한다. */
(times => {
  const c = document.getElementById('c').getContext('2d'), draw = c.fillText.bind(c), VISIBLE = 0.35, found = [];
  let seen = [];
  c.fillText = (s, x, y) => {
    const m = c.getTransform(), w = c.measureText(s), upright = Math.abs(m.b) + Math.abs(m.c) < 1e-6;
    if (c.globalAlpha > VISIBLE && s.trim() && upright) {
      const shift = c.textAlign === 'center' ? w.width / 2 : c.textAlign === 'right' ? w.width : 0;
      const left = m.a * (x - shift) + m.e, top = m.d * (y - w.actualBoundingBoxAscent) + m.f, bottom = m.d * (y + w.actualBoundingBoxDescent) + m.f;
      seen.push({ s, left, right: left + w.width * m.a, top, bottom });
    }
    draw(s, x, y);
  };
  for (const t of times) {
    seen = [];
    film.render(t);
    const shown = seen.filter(a => a.bottom > 0 && a.top < 1080);
    shown.forEach((a, i) => {
      if (a.left < 60 || a.right > 1860) found.push([t, '화면 밖', a.s]);
      shown.slice(i + 1).forEach(b => {
        const w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        if (w > 3 && h > 3) found.push([t, '겹침', a.s, b.s]);
      });
    });
  }
  delete c.fillText;
  return found;
})
