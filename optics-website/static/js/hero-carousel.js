(function () {
    "use strict";

    const arrowIcon = (direction) => {
        const path = direction === "previous"
            ? '<path d="m15 18-6-6 6-6" />'
            : '<path d="m9 18 6-6-6-6" />';
        return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${path}</svg>`;
    };

    function collectAdjacentHeroGroups(slides) {
        const groups = [];
        let current = [];

        slides.forEach((slide) => {
            const previous = current[current.length - 1];
            const isAdjacent = previous
                && previous.parentElement === slide.parentElement
                && previous.nextElementSibling === slide;

            if (current.length && !isAdjacent) {
                groups.push(current);
                current = [];
            }
            current.push(slide);
        });

        if (current.length) groups.push(current);
        return groups;
    }

    function enhanceGroup(slides, isPersian) {
        // A single hero is static: no swipe handlers, carousel controls, or dots.
        if (slides.length < 2) return;

        const parent = slides[0].parentElement;
        const carousel = document.createElement("div");
        carousel.className = "hero-carousel";
        carousel.setAttribute("role", "region");
        carousel.setAttribute("aria-roledescription", isPersian ? "اسلایدر" : "carousel");
        carousel.setAttribute("aria-label", isPersian ? "اسلایدهای ویژه" : "Featured slides");
        carousel.setAttribute("tabindex", "0");

        const track = document.createElement("div");
        track.className = "hero-carousel-track";
        parent.insertBefore(carousel, slides[0]);

        slides.forEach((slide, index) => {
            slide.classList.add("hero-carousel-slide");
            slide.setAttribute("role", "group");
            slide.setAttribute("aria-roledescription", isPersian ? "اسلاید" : "slide");
            slide.setAttribute("aria-label", isPersian
                ? `${index + 1} از ${slides.length}`
                : `${index + 1} of ${slides.length}`);
            track.appendChild(slide);
        });

        const controls = document.createElement("div");
        controls.className = "hero-carousel-controls";
        controls.setAttribute("role", "group");
        controls.setAttribute("aria-label", isPersian ? "کنترل اسلایدها" : "Slide controls");

        const previousButton = document.createElement("button");
        previousButton.type = "button";
        previousButton.className = "hero-carousel-arrow hero-carousel-prev";
        previousButton.setAttribute("aria-label", isPersian ? "اسلاید قبلی" : "Previous slide");
        previousButton.innerHTML = arrowIcon("previous");

        const nextButton = document.createElement("button");
        nextButton.type = "button";
        nextButton.className = "hero-carousel-arrow hero-carousel-next";
        nextButton.setAttribute("aria-label", isPersian ? "اسلاید بعدی" : "Next slide");
        nextButton.innerHTML = arrowIcon("next");

        const dots = document.createElement("div");
        dots.className = "hero-carousel-dots";
        dots.setAttribute("role", "group");
        dots.setAttribute("aria-label", isPersian ? "انتخاب اسلاید" : "Choose a slide");

        const dotButtons = slides.map((slide, index) => {
            const dot = document.createElement("button");
            dot.type = "button";
            dot.className = "hero-carousel-dot";
            dot.setAttribute("aria-label", isPersian
                ? `نمایش اسلاید ${index + 1}`
                : `Go to slide ${index + 1}`);
            dot.setAttribute("aria-current", index === 0 ? "true" : "false");
            dot.addEventListener("click", () => showSlide(index));
            dots.appendChild(dot);
            return dot;
        });

        controls.append(previousButton, nextButton, dots);
        carousel.append(track, controls);

        let activeIndex = 0;
        function showSlide(nextIndex) {
            activeIndex = (nextIndex + slides.length) % slides.length;
            slides.forEach((slide, index) => {
                const active = index === activeIndex;
                slide.classList.toggle("is-active", active);
                slide.setAttribute("aria-hidden", active ? "false" : "true");
                if (active) {
                    slide.removeAttribute("inert");
                } else {
                    slide.setAttribute("inert", "");
                }
                dotButtons[index].setAttribute("aria-current", active ? "true" : "false");
            });
        }

        previousButton.addEventListener("click", () => showSlide(activeIndex - 1));
        nextButton.addEventListener("click", () => showSlide(activeIndex + 1));
        showSlide(0);

        carousel.addEventListener("keydown", (event) => {
            if (event.target.closest("a, button, input, textarea, select")) return;
            const isRTL = document.documentElement.dir === "rtl";
            if (event.key === "ArrowRight") {
                event.preventDefault();
                showSlide(activeIndex + (isRTL ? -1 : 1));
            } else if (event.key === "ArrowLeft") {
                event.preventDefault();
                showSlide(activeIndex + (isRTL ? 1 : -1));
            } else if (event.key === "Home") {
                event.preventDefault();
                showSlide(0);
            } else if (event.key === "End") {
                event.preventDefault();
                showSlide(slides.length - 1);
            }
        });

        let touchStartX = null;
        carousel.addEventListener("touchstart", (event) => {
            if (event.touches.length !== 1) return;
            touchStartX = event.touches[0].clientX;
        }, { passive: true });

        carousel.addEventListener("touchend", (event) => {
            if (touchStartX === null || !event.changedTouches.length) return;
            const delta = event.changedTouches[0].clientX - touchStartX;
            touchStartX = null;
            if (Math.abs(delta) < 45) return;
            const isRTL = document.documentElement.dir === "rtl";
            const advance = delta < 0 ? 1 : -1;
            showSlide(activeIndex + (isRTL ? -advance : advance));
        }, { passive: true });

        carousel.addEventListener("touchcancel", () => { touchStartX = null; }, { passive: true });
    }

    function initHeroCarousels() {
        const slides = Array.from(document.querySelectorAll("[data-hero-slide]"));
        if (slides.length < 2) return;
        const isPersian = document.documentElement.lang.toLowerCase().startsWith("fa");
        collectAdjacentHeroGroups(slides).forEach((group) => enhanceGroup(group, isPersian));
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", initHeroCarousels, { once: true });
    } else {
        initHeroCarousels();
    }
}());
