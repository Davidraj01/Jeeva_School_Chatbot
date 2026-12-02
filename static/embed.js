/* Embed after hosting: <script src="https://YOUR-HOST/static/embed.js" data-chat-url="https://YOUR-HOST"></script> */
(function () {
  const script = document.currentScript;
  const baseUrl = script.dataset.chatUrl || new URL(script.src).origin;
  const frame = document.createElement('iframe');

  frame.src = baseUrl + '/';
  frame.title = 'Jeeva Buddy AI';
  frame.allow = 'clipboard-write';
  frame.style.cssText =
    'position:fixed!important;right:0!important;bottom:0!important;left:auto!important;top:auto!important;' +
    'width:470px;height:820px;max-width:100vw;max-height:100vh;border:0;background:transparent;' +
    'z-index:2147483000!important';

  document.documentElement.appendChild(frame);
})();