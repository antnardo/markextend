// The formulas of a text that markextend rendered, typeset by KaTeX, the colours given by their code, and
// the videos of other sites, which load on a click. Load it after KaTeX. Two settings, on the tag itself since a strict policy refuses inline scripts:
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

  // The only addresses a player is loaded from, whatever the page says.
  const players = ["https://www.youtube-nocookie.com", "https://player.vimeo.com"];

  function known(figure) {
    try {
      return players.includes(new URL(figure.getAttribute("data-lecteur")).origin);
    } catch (error) {
      return false; // not an address
    }
  }

  // The frame of a video comes hidden: without this script its button would do nothing.
  function showVideos(root) {
    root.querySelectorAll("figure[data-lecteur] > div[hidden]").forEach(function (frame) {
      frame.hidden = !known(frame.parentNode);
    });
  }

  function play(event) {
    const button = event.target instanceof Element && event.target.closest("figure[data-lecteur] > div > button");
    if (!button) return;
    const figure = button.closest("figure");
    if (!known(figure)) return;
    const player = document.createElement("iframe");
    player.title = figure.getAttribute("data-titre");
    player.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
    player.allowFullscreen = true;
    // YouTube refuses to play for a page that does not say where it is (error 153). Only the
    // origin goes, and the policy of the rest of the page is left alone.
    player.referrerPolicy = "strict-origin-when-cross-origin";
    player.src = figure.getAttribute("data-lecteur");
    button.parentNode.replaceChildren(player);
    player.focus(); // the button that had it is gone
  }

  function read(root) {
    typeset(root);
    colour(root);
    showVideos(root);
  }

  document.addEventListener("click", play); // on the document: a text shown later needs nothing more

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { read(document); });
  } else {
    read(document);
  }
  (settings.events || "").split(/\s+/).filter(Boolean).forEach(function (name) {
    document.addEventListener(name, function (event) { read(event.target); });
  });
})();
