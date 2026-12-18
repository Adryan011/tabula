/* Tabula resources: language switch shared by every resource page.
   The choice is stored under the same key as the app (tabula.lang), so it carries over.
   Nothing is sent anywhere. */
(function () {
  var KEY = 'tabula.lang';
  var lang = null;
  try { lang = localStorage.getItem(KEY); } catch (e) {}
  if (lang !== 'es' && lang !== 'en') lang = (navigator.language || '').toLowerCase().indexOf('es') === 0 ? 'es' : 'en';
  var root = document.documentElement;
  function apply() {
    root.dataset.lang = lang;
    root.lang = lang;
    var b = document.getElementById('langBtn');
    if (b) { b.textContent = lang === 'es' ? 'English' : 'Español'; b.lang = lang === 'es' ? 'en' : 'es'; }
    var t = root.dataset['title' + (lang === 'es' ? 'Es' : 'En')];
    if (t) document.title = t;
    document.dispatchEvent(new CustomEvent('tabula:lang', { detail: lang }));
  }
  window.tabulaLang = function () { return lang; };
  window.tabulaSetLang = function (l) { lang = l; try { localStorage.setItem(KEY, lang); } catch (e) {} apply(); };
  document.addEventListener('click', function (e) {
    if (e.target.closest('#langBtn')) window.tabulaSetLang(lang === 'es' ? 'en' : 'es');
  });
  apply();
  // Offline use: the app's service worker (../sw.js) keeps these pages on the device. It downloads nothing else and sends nothing anywhere.
  try {
    if ('serviceWorker' in navigator && /^https?:$/.test(location.protocol))
      navigator.serviceWorker.register('../sw.js', { scope: '../', updateViaCache: 'none' }).catch(function () {});
  } catch (e) {}
})();
