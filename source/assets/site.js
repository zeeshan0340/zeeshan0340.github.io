'use strict';
(() => {
  const panel = document.querySelector('.mast');
  const toggle = panel.querySelector('.toggle');
  toggle.hidden = false;
  panel.classList.add('enhanced');
  const menu = open => {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    panel.classList.toggle('open', open);
  };
  toggle.addEventListener('click', () => menu(!panel.classList.contains('open')));
  document.addEventListener('click', event => {
    if (!toggle.contains(event.target)) menu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && panel.classList.contains('open')) {
      menu(false); toggle.focus();
    }
  });
  panel.addEventListener('focusout', event => {
    if (event.relatedTarget && !panel.contains(event.relatedTarget)) menu(false);
  });
  const copy = document.querySelector('[data-copy]');
  copy.hidden = false;
  copy.addEventListener('click', async () => {
    const notice = copy.parentElement.querySelector('small');
    try {
      await navigator.clipboard.writeText(copy.dataset.copy);
      notice.textContent = 'Email copied';
    } catch (err) {
      const range = document.createRange();
      range.selectNodeContents(copy.previousElementSibling);
      window.getSelection().removeAllRanges();
      window.getSelection().addRange(range);
      notice.textContent = 'Address selected. Use Copy.';
    }
    setTimeout(() => { notice.textContent = ''; }, 3400);
  });

  const choices = [...document.querySelectorAll('[data-filter]')];
  if (choices.length) {
    const filter = (choice) => {
      if (!choices.some(el => el.dataset.filter === choice)) choice = 'all';
      choices.forEach(el => el.setAttribute('aria-current', String(el.dataset.filter === choice)));
      let total = 0;
      document.querySelectorAll('[data-category]').forEach(el => {
        el.hidden = choice !== 'all' && !el.dataset.category.split(' ').includes(choice);
        if (!el.hidden) total += 1;
      });
      document.getElementById('counter').textContent = total + ' projects shown';
    };
    const byURL = () => filter(new URLSearchParams(location.search).get('area'));
    choices.forEach(el => el.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button !== 0) return;
      event.preventDefault();
      filter(el.dataset.filter);
      try { history.replaceState({}, '', el.href); } catch (err) { /* file preview */ }
    }));
    window.addEventListener('popstate', byURL);
    byURL();
  }
  const back = document.querySelector('[data-back]');
  if (back && document.referrer && location.protocol !== 'file:') {
    const from = new URL(document.referrer);
    if (from.origin === location.origin && from.pathname === '/') back.href = from.pathname + from.search + '#projects';
  }

  // Sobel first derivatives are computed only in the browser, on the bundled photo.
  const source = document.getElementById('portrait');
  if (!source) return;
  const wrap = source.closest('.compare');
  const canvas = wrap.querySelector('canvas');
  const slider = wrap.querySelector('input');
  const update = () => {
    wrap.style.setProperty('--split', slider.value + '%');
    slider.setAttribute('aria-valuetext', slider.value + '% original image, ' + (100-slider.value) + '% edges');
  };
  function sobel() {
    if (!source.naturalWidth) return;
    const ctx = canvas.getContext('2d', {willReadFrequently: true});
    if (!ctx) return;
    const W = canvas.width, H = canvas.height;
    ctx.drawImage(source, 0, 0, W, H);
    let dest;
    try { dest = ctx.getImageData(0, 0, W, H); } catch (_) {return;}
    const pixels = dest.data;
    const gray = new Float32Array(W*H);
    for (let i=0; i<gray.length; ++i) {
      gray[i] = 0.299*pixels[4*i]+0.587*pixels[4*i+1]+0.114*pixels[4*i+2];
    }
    for (let y=0; y<H; y++) {
      for (let x=0; x<W; x++) {
        const p = y*W+x;
        let e = 0;
        if (x && y && x<W-1 && y<H-1) {
          const dx = (gray[p-W+1]+2*gray[p+1]+gray[p+W+1]) - (gray[p-W-1]+2*gray[p-1]+gray[p+W-1]);
          const dy = (gray[p+W-1]+2*gray[p+W]+gray[p+W+1]) - (gray[p-W-1]+2*gray[p-W]+gray[p-W+1]);
          e = Math.min(1, Math.hypot(dx,dy)/117);
        }
        // Indigo tonal base plus cyan highlights for large gradients.
        const v = gray[p]/255;
        const grid = (x % 32 === 0 || y % 32 === 0) ? 5 : 0;
        pixels[4*p]   = 9 + v*23 + e*96 + grid;
        pixels[4*p+1] = 23 + v*51 + e*178 + grid;
        pixels[4*p+2] = 64 + v*134 + e*173 + grid;
      }
    }
    ctx.putImageData(dest, 0, 0);
    canvas.hidden = slider.hidden = wrap.querySelector('.seam').hidden = document.getElementById('filter-help').hidden = false;
    slider.addEventListener('input', update);
    update();
  }
  if (source.complete) sobel(); else source.addEventListener('load', sobel, {once: true});
})();
