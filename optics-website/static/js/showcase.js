(function () {
    "use strict";

    function initShowcases() {
        document.querySelectorAll("[data-showcase]").forEach((showcase) => {
            const panels = Array.from(showcase.querySelectorAll("[data-showcase-panel]"));
            const triggers = Array.from(showcase.querySelectorAll("[data-showcase-trigger]"));
            if (panels.length < 2 || triggers.length !== panels.length) return;

            function activate(index, moveFocus) {
                const activeIndex = Math.max(0, Math.min(index, panels.length - 1));
                panels.forEach((panel, panelIndex) => {
                    const active = panelIndex === activeIndex;
                    panel.hidden = !active;
                    panel.classList.toggle("is-active", active);
                });
                triggers.forEach((trigger, triggerIndex) => {
                    const active = triggerIndex === activeIndex;
                    trigger.classList.toggle("is-active", active);
                    trigger.setAttribute("aria-selected", active ? "true" : "false");
                    trigger.setAttribute("tabindex", active ? "0" : "-1");
                });
                if (moveFocus) triggers[activeIndex].focus();
            }

            triggers.forEach((trigger, index) => {
                trigger.addEventListener("click", () => activate(index, false));
                trigger.addEventListener("keydown", (event) => {
                    let next = index;
                    if (event.key === "ArrowRight") next = index + (document.documentElement.dir === "rtl" ? -1 : 1);
                    else if (event.key === "ArrowLeft") next = index + (document.documentElement.dir === "rtl" ? 1 : -1);
                    else if (event.key === "Home") next = 0;
                    else if (event.key === "End") next = triggers.length - 1;
                    else return;
                    event.preventDefault();
                    if (next < 0) next = triggers.length - 1;
                    if (next >= triggers.length) next = 0;
                    activate(next, true);
                });
            });
            activate(0, false);
        });
    }

    function initLogoMarquees() {
        if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
        document.querySelectorAll("[data-logo-marquee]").forEach((marquee) => {
            const track = marquee.querySelector(".block-logo-marquee-track");
            if (!track || track.dataset.marqueeReady) return;
            const originals = Array.from(track.children);
            if (!originals.length) return;

            // Repeat the original logo set until it is wide enough for a seamless two-part loop.
            let safety = 0;
            while (track.scrollWidth < marquee.clientWidth * 1.15 && safety < 8) {
                originals.forEach((item) => track.appendChild(item.cloneNode(true)));
                safety += 1;
            }
            Array.from(track.children).forEach((item) => {
                const clone = item.cloneNode(true);
                clone.setAttribute("aria-hidden", "true");
                clone.querySelectorAll("a, button, [tabindex]").forEach((focusable) => focusable.setAttribute("tabindex", "-1"));
                track.appendChild(clone);
            });
            track.dataset.marqueeReady = "true";
        });
    }

    function init() {
        initShowcases();
        initLogoMarquees();
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init, { once: true });
    else init();
}());
