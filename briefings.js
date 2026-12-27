(function () {
  function fallbackThumb(img) {
    var fallback = img.getAttribute("data-fallback");
    if (!fallback || img.getAttribute("src") === fallback) return;
    img.setAttribute("src", fallback);
  }

  document.querySelectorAll("[data-yt-facade]").forEach(function (facade) {
    var img = facade.querySelector("img");
    if (img) {
      var maybeFallback = function () {
        if (!img.naturalWidth || img.naturalWidth <= 120) fallbackThumb(img);
      };
      img.addEventListener("error", maybeFallback);
      img.addEventListener("load", maybeFallback);
      if (img.complete) maybeFallback();
    }

    var play = facade.querySelector(".yt-play");
    if (!play) return;

    play.addEventListener("click", function () {
      var id = facade.getAttribute("data-yt-id");
      var title = facade.getAttribute("data-yt-title") || "YouTube video";
      if (!id) return;

      var iframe = document.createElement("iframe");
      iframe.src =
        "https://www.youtube-nocookie.com/embed/" +
        encodeURIComponent(id) +
        "?autoplay=1&rel=0&cc_load_policy=1";
      iframe.title = title;
      iframe.allow =
        "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
      iframe.allowFullscreen = true;
      iframe.setAttribute("referrerpolicy", "strict-origin-when-cross-origin");
      iframe.setAttribute("loading", "eager");
      facade.replaceChildren(iframe);
      iframe.focus();
    });
  });
})();
