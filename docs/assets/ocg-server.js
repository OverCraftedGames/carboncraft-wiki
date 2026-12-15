// Marks each page with the server it belongs to. Skyblock pages get Skyblock's accent (end of
// ocg-survival.css) and the light Cloud Harbour look (ocg-skyblock.css, keyed on html.ocg-sky,
// which overrides/main.html also sets before the first paint). document$ fires on load and on
// every instant navigation, which doesn't reload <body>.
document$.subscribe(function () {
  var skyblock = location.pathname.indexOf("/skyblock/") === 0;
  document.body.dataset.ocgServer = skyblock ? "skyblock" : "survival";
  document.documentElement.classList.toggle("ocg-sky", skyblock);
});
