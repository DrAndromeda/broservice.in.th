/** Tailwind build config for BroService (CDN replacement) */
module.exports = {
  content: ['./**/*.html', './assets/js/**/*.js'],
  darkMode: 'class',
  corePlugins: { preflight: false },
  theme: { extend: {} },
  plugins: [],
};
