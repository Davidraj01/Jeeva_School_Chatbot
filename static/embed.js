/* Embed after hosting: <script src="https://YOUR-HOST/static/embed.js" data-chat-url="https://YOUR-HOST"></script> */
(function () {
  if (document.getElementById('jeeva-buddy-widget-frame')) return;

  const script =
    document.currentScript ||
    Array.from(document.scripts).find((s) => s.src && s.src.includes('embed.js'));

  const baseUrl = (
    (script && script.dataset && script.dataset.chatUrl) ||
    window.JEEVA_BUDDY_URL ||
    (script && script.src ? new URL(script.src).origin : '')
  ).replace(/\/+$/, '');

  if (!baseUrl) return;

  const frame = document.createElement('iframe');
  frame.id = 'jeeva-buddy-widget-frame';
  frame.src = baseUrl + '/';
  frame.title = 'Jeeva Buddy AI';
  frame.allow = 'clipboard-write';
  frame.setAttribute('allowtransparency', 'true');

  function applySize(open) {
    const mobile = window.innerWidth <= 520;
    const width = open ? (mobile ? '100vw' : '470px') : mobile ? '125px' : '165px';
    const height = open ? (mobile ? '100dvh' : '820px') : mobile ? '125px' : '165px';

    frame.style.cssText =
      'position:fixed!important;right:0!important;bottom:0!important;left:auto!important;top:auto!important;' +
      'width:' + width + '!important;height:' + height + '!important;max-width:100vw!important;max-height:100vh!important;' +
      'border:0!important;margin:0!important;padding:0!important;background:transparent!important;' +
      'color-scheme:normal!important;overflow:hidden!important;z-index:2147483000!important;';
  }

  applySize(false);

  let isOpen = false;
  window.addEventListener('message', function (event) {
    if (event.source !== frame.contentWindow) return;
    if (event.data && event.data.type === 'jeeva-buddy-resize') {
      isOpen = Boolean(event.data.open);
      applySize(isOpen);
    }
  });

  window.addEventListener('resize', function () {
    applySize(isOpen);
  });

  (document.documentElement || document.body).appendChild(frame);
})();
