// SPDX-License-Identifier: Apache-2.0
// Laddas synkront i <head> så att valt färgläge gäller innan sidan ritas (ingen blinkning).
(function () {
  var d = document.documentElement;
  d.className += " js";
  try {
    var t = localStorage.getItem("skillverket-tema");
    if (t === "light" || t === "dark") d.setAttribute("data-theme", t);
  } catch (e) { /* lagring avstängd: följ systemet */ }
})();
