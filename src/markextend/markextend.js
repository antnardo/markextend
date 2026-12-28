// The formulas of a text that markextend rendered, typeset by KaTeX, and the colours given by their code.
// Load it after KaTeX. Two settings, on the tag itself since a strict policy refuses inline scripts:
//   data-macros='{"\\vv": "\\overrightarrow{#1}"}'   KaTeX macros, in JSON
//   data-events="htmx:afterSwap"                     events after which their target is read again
(function () {
  "use strict";
  const settings = document.currentScript.dataset;
  const macros = JSON.parse(settings.macros || "{}");

  function typeset(root) {
    if (!window.katex) return;
    root.querySelectorAll(".math").forEach(function (node) {
      // A wrapper has the class too: only the innermost is a formula.
      if (node.hasAttribute("data-rendu") || node.querySelector(".math")) return;
      try {
        window.katex.render(node.textContent, node, {
          displayMode: node.classList.contains("affichee"),
          throwOnError: false,
          trust: false,
          macros: { ...macros }, // a copy: \gdef in a formula would change the next ones
        });
      } catch (error) {
        return; // the LaTeX stays as text
      }
      // KaTeX also writes style attributes, for the arrow of \vec or the frame of \fbox. A policy
      // that refuses them lets the same styles through the CSSOM.
      node.querySelectorAll("[style]").forEach(function (element) {
        element.style.cssText = element.getAttribute("style");
      });
      node.setAttribute("data-rendu", "1");
    });
  }

  function colour(root) {
    root.querySelectorAll("[data-couleur]").forEach(function (node) {
      node.style.color = node.getAttribute("data-couleur");
    });
  }

  function read(root) {
    typeset(root);
    colour(root);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { read(document); });
  } else {
    read(document);
  }
  (settings.events || "").split(/\s+/).filter(Boolean).forEach(function (name) {
    document.addEventListener(name, function (event) { read(event.target); });
  });
})();
