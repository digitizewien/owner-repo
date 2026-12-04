// Barrierefreies Label für den "Senden"-Button des Chat-Widgets.
// Nur nötig, wenn das Widget selbst keine Beschriftung erlaubt. Selektor im
// Browser-Inspector prüfen und ggf. anpassen. Im Footer einbinden.
(function () {
  function fix() {
    document.querySelectorAll('button:not([aria-label])').forEach(function (b) {
      var inChat = b.closest('[class*="chat"],[id*="chat"],[class*="widget"]');
      if (inChat && !b.textContent.trim()) b.setAttribute('aria-label', 'Nachricht senden');
    });
  }
  fix();
  new MutationObserver(fix).observe(document.body, { childList: true, subtree: true });
})();
