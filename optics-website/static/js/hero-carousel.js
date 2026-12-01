/**
 * Hero carousel.
 *
 * Every hero StreamField block renders as a standalone <section data-hero-slide>.
 * Consecutive hero sections are grouped into one accessible carousel with
 * previous/next buttons, slide dots, autoplay (paused on hover/focus, disabled
 * for prefers-reduced-motion), keyboard arrows and touch swipe.
 * A single hero is left untouched.
 */
(function () {
    "use strict";

    var INTERVAL = 7000;
    var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var isRtl = document.documentElement.getAttribute("dir") === "rtl";

    var ICONS = {
        prev: '<path d="m15 6-6 6 6 6"/>',
        next: '<path d="m9 6 6 6-6 6"/>',
        pause: '<path d="M9 5v14M15 5v14"/>',
        play: '<path d="M7 5v14l12-7Z"/>'
    };

    function icon(name, flip) {
        return '<svg class="icon' + (flip ? " icon-flip" : "") + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" ' +
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' +
            ICONS[name] + "</svg>";
    }

    function collectGroups() {
        var groups = [];
        var seen = new Set();
        document.querySelectorAll("[data-hero-slide]").forEach(function (slide) {
            if (seen.has(slide)) {
                return;
            }
            var group = [slide];
            seen.add(slide);
            var next = slide.nextElementSibling;
            while (next && next.hasAttribute("data-hero-slide")) {
                group.push(next);
                seen.add(next);
                next = next.nextElementSibling;
            }
            groups.push(group);
        });
        return groups;
    }

    function makeButton(className, label, html) {
        var button = document.createElement("button");
        button.type = "button";
        button.className = className;
        button.setAttribute("aria-label", label);
        button.title = label;
        button.innerHTML = html;
        return button;
    }

    function setup(slides) {
        var first = slides[0];
        var labels = {
            carousel: first.getAttribute("data-carousel-label") || "Featured slides",
            previous: first.getAttribute("data-previous-label") || "Previous slide",
            next: first.getAttribute("data-next-label") || "Next slide",
            goTo: first.getAttribute("data-go-to-label") || "Go to slide",
            pause: first.getAttribute("data-pause-label") || "Pause autoplay",
            play: first.getAttribute("data-play-label") || "Resume autoplay"
        };

        var carousel = document.createElement("div");
        carousel.className = "hero-carousel";
        carousel.setAttribute("role", "region");
        carousel.setAttribute("aria-roledescription", "carousel");
        carousel.setAttribute("aria-label", labels.carousel);
        first.parentNode.insertBefore(carousel, first);

        var total = slides.length;
        slides.forEach(function (slide, index) {
            carousel.appendChild(slide);
            slide.setAttribute("role", "group");
            slide.setAttribute("aria-roledescription", "slide");
            slide.setAttribute("aria-label", (index + 1) + " / " + total);
            /* Only one <h1> per page: later slides use <h2> visually identical. */
            if (index > 0) {
                var heading = slide.querySelector("h1");
                if (heading) {
                    var replacement = document.createElement("h2");
                    replacement.className = heading.className;
                    replacement.setAttribute("dir", heading.getAttribute("dir") || "auto");
                    replacement.innerHTML = heading.innerHTML;
                    heading.replaceWith(replacement);
                }
            }
        });

        var controls = document.createElement("div");
        controls.className = "container hero-carousel__controls";
        var dots = document.createElement("div");
        dots.className = "hero-carousel__dots";
        var dotButtons = slides.map(function (_, index) {
            var dot = makeButton("hero-carousel__dot", labels.goTo + " " + (index + 1), "");
            dot.addEventListener("click", function () {
                goTo(index, true);
            });
            dots.appendChild(dot);
            return dot;
        });
        var prev = makeButton("hero-carousel__button", labels.previous, icon("prev", true));
        var next = makeButton("hero-carousel__button", labels.next, icon("next", true));
        var toggle = makeButton("hero-carousel__button", labels.pause, icon("pause"));
        controls.appendChild(dots);
        controls.appendChild(prev);
        controls.appendChild(next);
        if (!reduceMotion) {
            controls.appendChild(toggle);
        }
        carousel.appendChild(controls);

        var current = 0;
        var timer = null;
        var userPaused = reduceMotion;
        var hoverPaused = false;

        function goTo(index, fromUser) {
            current = (index + total) % total;
            slides.forEach(function (slide, i) {
                var active = i === current;
                slide.classList.toggle("is-active", active);
                slide.setAttribute("aria-hidden", active ? "false" : "true");
                if ("inert" in slide) {
                    slide.inert = !active;
                }
            });
            dotButtons.forEach(function (dot, i) {
                dot.setAttribute("aria-current", i === current ? "true" : "false");
            });
            if (fromUser) {
                restart();
            }
        }

        function stop() {
            if (timer) {
                window.clearInterval(timer);
                timer = null;
            }
        }

        function restart() {
            stop();
            if (!userPaused && !hoverPaused && !document.hidden) {
                timer = window.setInterval(function () {
                    goTo(current + 1, false);
                }, INTERVAL);
            }
        }

        prev.addEventListener("click", function () { goTo(current - 1, true); });
        next.addEventListener("click", function () { goTo(current + 1, true); });
        toggle.addEventListener("click", function () {
            userPaused = !userPaused;
            var label = userPaused ? labels.play : labels.pause;
            toggle.setAttribute("aria-label", label);
            toggle.title = label;
            toggle.innerHTML = icon(userPaused ? "play" : "pause");
            restart();
        });

        carousel.addEventListener("mouseenter", function () { hoverPaused = true; stop(); });
        carousel.addEventListener("mouseleave", function () { hoverPaused = false; restart(); });
        carousel.addEventListener("focusin", function () { hoverPaused = true; stop(); });
        carousel.addEventListener("focusout", function (event) {
            if (!carousel.contains(event.relatedTarget)) {
                hoverPaused = false;
                restart();
            }
        });
        document.addEventListener("visibilitychange", restart);

        carousel.addEventListener("keydown", function (event) {
            if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") {
                return;
            }
            var forward = event.key === "ArrowRight";
            if (isRtl) {
                forward = !forward;
            }
            goTo(current + (forward ? 1 : -1), true);
        });

        var startX = null;
        carousel.addEventListener("touchstart", function (event) {
            startX = event.touches[0].clientX;
        }, { passive: true });
        carousel.addEventListener("touchend", function (event) {
            if (startX === null) {
                return;
            }
            var delta = event.changedTouches[0].clientX - startX;
            startX = null;
            if (Math.abs(delta) < 50) {
                return;
            }
            var forward = delta < 0;
            if (isRtl) {
                forward = !forward;
            }
            goTo(current + (forward ? 1 : -1), true);
        }, { passive: true });

        goTo(0, false);
        restart();
    }

    collectGroups().forEach(function (group) {
        if (group.length > 1) {
            setup(group);
        }
    });
})();
