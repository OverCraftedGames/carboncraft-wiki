// Marks each page with the server it belongs to, so Skyblock pages get Skyblock's accent
// (see the end of ocg-survival.css). document$ fires on load and on every instant
// navigation, which doesn't reload <body>.
document$.subscribe(function () {
  var skyblock = location.pathname.indexOf("/skyblock/") === 0;
  document.body.dataset.ocgServer = skyblock ? "skyblock" : "survival";
});
