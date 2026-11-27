// Interfaz local, sin bibliotecas externas ni conexiones a Internet.
(function () {
  'use strict';
  const STORAGE_KEY = 'techlab-pcbuilder-theme';
  const root = document.documentElement;
  const button = document.getElementById('theme-toggle');
  const label = document.getElementById('theme-text');
  const icon = document.getElementById('theme-icon');

  function applyTheme(theme) {
    const safeTheme = theme === 'light' ? 'light' : 'dark';
    root.dataset.theme = safeTheme;
    if (button) {
      const dark = safeTheme === 'dark';
      button.setAttribute('aria-label', dark ? 'Activar modo claro' : 'Activar modo oscuro');
      button.setAttribute('aria-pressed', String(!dark));
      button.title = dark ? 'Cambiar a modo claro' : 'Cambiar a modo oscuro';
    }
    if (label) label.textContent = safeTheme === 'dark' ? 'Modo claro' : 'Modo oscuro';
    if (icon) icon.textContent = safeTheme === 'dark' ? '☀' : '☾';
    const themeColor = document.querySelector('meta[name="theme-color"]');
    if (themeColor) themeColor.content = safeTheme === 'dark' ? '#002643' : '#f4f9ff';
  }

  applyTheme(root.dataset.theme);
  if (button) {
    button.addEventListener('click', function () {
      const nextTheme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      applyTheme(nextTheme);
      try { localStorage.setItem(STORAGE_KEY, nextTheme); } catch (error) { /* Privacy settings may disable storage. */ }
    });
  }
})();
