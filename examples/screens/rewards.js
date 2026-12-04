/* Demo only: earn a star, update aria-label, show a toast. */
var n = 3;
document.getElementById("earn").addEventListener("click", function () {
  if (n < 5) { n++; ux4gKids.stars(document.getElementById("big"), n, 5); ux4gKids.toast("Yay! Star number " + n + "!"); }
  else ux4gKids.toast("All 5 stars. Come back tomorrow!", { kind: "info" });
});
