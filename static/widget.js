(() => {
  const p = document.getElementById('panel');
  const l = document.getElementById('launcher');
  const x = document.getElementById('close');
  const f = document.getElementById('form');
  const i = document.getElementById('input');
  const m = document.getElementById('messages');
  const a = document.getElementById('actions');
  let history = [];

  function notifyParent(open) {
    if (window.parent && window.parent !== window) {
      window.parent.postMessage({ type: 'jeeva-buddy-resize', open: Boolean(open) }, '*');
    }
  }

  function toggle(v) {
    const open = p.classList.toggle('open', v);
    p.setAttribute('aria-hidden', String(!open));
    notifyParent(open);
    if (open) {
      setTimeout(() => i.focus(), 150);
    }
  }

  l.onclick = () => toggle(!p.classList.contains('open'));
  x.onclick = () => toggle(false);
  notifyParent(false);

  function add(t, role) {
    const d = document.createElement('div');
    d.className = role;
    d.textContent = t;
    m.appendChild(d);
    m.scrollTop = m.scrollHeight;
    return d;
  }

  async function ask(t) {
    t = t.trim();
    if (!t) return;
    a.style.display = 'none';
    add(t, 'user');
    history.push({ role: 'user', content: t });
    i.value = '';
    i.style.height = 'auto';
    const wait = add('Jeeva Buddy is thinking…', 'answer');
    try {
      const r = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ messages: history })
      });
      let data = {};
      try {
        data = await r.json();
      } catch (_) {}
      if (!r.ok) throw Error(data.detail || 'Request failed (' + r.status + ')');
      wait.remove();
      add(data.reply, 'answer');
      history.push({ role: 'assistant', content: data.reply });
    } catch (e) {
      wait.textContent = e.message + ' Check the server and API key.';
    }
  }

  f.onsubmit = (e) => {
    e.preventDefault();
    ask(i.value);
  };

  i.onkeydown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      f.requestSubmit();
    }
  };

  i.oninput = () => {
    i.style.height = 'auto';
    i.style.height = Math.min(i.scrollHeight, 70) + 'px';
  };

  a.onclick = (e) => {
    const b = e.target.closest('[data-q]');
    if (b) ask(b.dataset.q);
  };
})();
