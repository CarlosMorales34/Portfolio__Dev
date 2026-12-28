const root = document.documentElement;

document.getElementById('theme').addEventListener('click', () => {
  root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
  localStorage.theme = root.dataset.theme;
});

const translatable = [...document.querySelectorAll('[data-en]')];
const spanish = translatable.map((el) => el.textContent);

function setLanguage(lang) {
  translatable.forEach((el, i) => {
    el.textContent = lang === 'en' ? el.dataset.en : spanish[i];
  });
  root.lang = lang;
  document.getElementById('lang').textContent = lang === 'en' ? 'ES' : 'EN';
  document.querySelectorAll('.cv').forEach((link) => {
    link.href = `static/documents/CarlosMoralesCV${lang === 'en' ? 'En' : 'Es'}.pdf`;
  });
  localStorage.lang = lang;
}

document.getElementById('lang').addEventListener('click', () => setLanguage(root.lang === 'en' ? 'es' : 'en'));
if (localStorage.lang === 'en') setLanguage('en');
