/**
 * Showcase tabs (category / product showcase blocks) and logo marquees.
 *
 * Tabs follow the WAI-ARIA tabs pattern: click or arrow keys (mirrored in RTL),
 * Home/End, roving tabindex. Logo marquees repeat their items for a
 * seamless loop; the copies are hidden from assistive technology and from the
 * tab order.
 */
(function () {
    "use strict";

    var isRtl = document.documentElement.getAttribute("dir") === "rtl";
    var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    function initShowcase(showcase) {
        var triggers = Array.prototype.slice.call(showcase.querySelectorAll("[data-showcase-trigger]"));
        var panels = Array.prototype.slice.call(showcase.querySelectorAll("[data-showcase-panel]"));
        if (triggers.length < 2 || triggers.length !== panels.length) {
            return;
        }

        triggers.forEach(function (trigger, index) {
            if (!trigger.id) {
                trigger.id = (panels[index].id || "showcase-panel-" + index) + "-tab";
            }
            panels[index].setAttribute("aria-labelledby", trigger.id);
        });

        function activate(index, focus) {
            triggers.forEach(function (trigger, i) {
                var active = i === index;
                trigger.classList.toggle("is-active", active);
                trigger.setAttribute("aria-selected", active ? "true" : "false");
                trigger.setAttribute("tabindex", active ? "0" : "-1");
                panels[i].classList.toggle("is-active", active);
                panels[i].hidden = !active;
            });
            if (focus) {
                triggers[index].focus();
                triggers[index].scrollIntoView({ block: "nearest", inline: "nearest", behavior: reduceMotion ? "auto" : "smooth" });
            }
        }

        triggers.forEach(function (trigger, index) {
            trigger.addEventListener("click", function () {
                activate(index, false);
            });
            trigger.addEventListener("keydown", function (event) {
                var target = null;
                var forwardKey = isRtl ? "ArrowLeft" : "ArrowRight";
                var backKey = isRtl ? "ArrowRight" : "ArrowLeft";
                if (event.key === forwardKey) {
                    target = (index + 1) % triggers.length;
                } else if (event.key === backKey) {
                    target = (index - 1 + triggers.length) % triggers.length;
                } else if (event.key === "Home") {
                    target = 0;
                } else if (event.key === "End") {
                    target = triggers.length - 1;
                }
                if (target !== null) {
                    event.preventDefault();
                    activate(target, true);
                }
            });
        });
    }

    function initMarquee(marquee) {
        var track = marquee.querySelector(".logo-marquee__track");
        if (!track || reduceMotion) {
            return;
        }
        var items = Array.prototype.slice.call(track.children);
        if (items.length < 4) {
            return; /* Few logos: keep the static, centred row. */
        }

        /* Measure one set laid out on a single line. */
        marquee.classList.add("is-animated");
        var setWidth = track.scrollWidth;
        if (!setWidth) {
            marquee.classList.remove("is-animated");
            return;
        }

        /* The track scrolls by 50%, so each half must be at least as wide as
           the viewport: repeat the set r times per half (2r sets in total). */
        var repeats = Math.max(1, Math.ceil(marquee.clientWidth / setWidth));
        var copies = repeats * 2 - 1;
        for (var copy = 0; copy < copies; copy++) {
            items.forEach(function (item) {
                var clone = item.cloneNode(true);
                clone.setAttribute("aria-hidden", "true");
                clone.querySelectorAll("a, button, [tabindex]").forEach(function (element) {
                    element.setAttribute("tabindex", "-1");
                });
                track.appendChild(clone);
            });
        }
        /* Constant speed (~40px/s) whatever the number of logos. */
        track.style.animationDuration = Math.max(20, Math.round((setWidth * repeats) / 40)) + "s";
    }

    document.querySelectorAll("[data-showcase]").forEach(initShowcase);
    document.querySelectorAll("[data-logo-marquee]").forEach(initMarquee);
})();
