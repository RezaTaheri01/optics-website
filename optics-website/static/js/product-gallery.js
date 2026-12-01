/**
 * Product gallery: clicking a thumbnail swaps the main image, its alt text and
 * the caption. The responsive srcset of the primary image is dropped on first
 * swap so the browser does not keep showing the original picture.
 */
(function () {
    "use strict";

    document.querySelectorAll("[data-product-gallery]").forEach(function (gallery) {
        var image = gallery.querySelector("[data-gallery-image]");
        var caption = gallery.querySelector("[data-gallery-caption]");
        var thumbs = Array.prototype.slice.call(gallery.querySelectorAll("[data-image]"));
        if (!image || !thumbs.length) {
            return;
        }

        function show(thumb) {
            var src = thumb.getAttribute("data-image");
            if (!src || src === image.getAttribute("src")) {
                return;
            }
            image.classList.add("is-loading");
            image.removeAttribute("srcset");
            image.removeAttribute("sizes");
            image.removeAttribute("width");
            image.removeAttribute("height");
            image.onload = function () {
                image.classList.remove("is-loading");
            };
            image.setAttribute("src", src);
            image.setAttribute("alt", thumb.getAttribute("data-alt") || "");

            if (caption) {
                var text = thumb.getAttribute("data-caption") || "";
                caption.textContent = text;
                caption.hidden = !text;
            }

            thumbs.forEach(function (other) {
                var active = other === thumb;
                other.classList.toggle("is-active", active);
                other.setAttribute("aria-pressed", active ? "true" : "false");
            });
        }

        thumbs.forEach(function (thumb) {
            thumb.addEventListener("click", function () {
                show(thumb);
            });
        });
    });
})();
