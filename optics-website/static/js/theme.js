/**
 * Light / dark theme toggle.
 *
 * The initial theme is applied by an inline script in <head> (no flash of the
 * wrong theme). This file wires the header toggle, persists an explicit choice
 * in localStorage under "theme", and follows the operating-system preference
 * while the user has not made an explicit choice.
 */
(function () {
    "use strict";

    var STORAGE_KEY = "theme";
    var root = document.documentElement;
    var media = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
    var THEME_COLORS = { light: "#f5f7fb", dark: "#070c16" };

    function readStored() {
        try {
            var value = localStorage.getItem(STORAGE_KEY);
            return value === "light" || value === "dark" ? value : null;
        } catch (error) {
            return null;
        }
    }

    function store(theme) {
        try {
            localStorage.setItem(STORAGE_KEY, theme);
        } catch (error) {
            /* Storage unavailable: the choice lasts for this page view only. */
        }
    }

    function systemTheme() {
        return media && media.matches ? "dark" : "light";
    }

    function currentTheme() {
        return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
    }

    function apply(theme) {
        root.setAttribute("data-theme", theme);
        document.querySelectorAll('meta[name="theme-color"]').forEach(function (meta) {
            meta.setAttribute("content", THEME_COLORS[theme]);
        });
        document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
            button.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
        });
    }

    apply(readStored() || currentTheme() || systemTheme());

    document.addEventListener("click", function (event) {
        var button = event.target.closest("[data-theme-toggle]");
        if (!button) {
            return;
        }
        var next = currentTheme() === "dark" ? "light" : "dark";
        store(next);
        apply(next);
    });

    if (media) {
        var onSystemChange = function (event) {
            if (!readStored()) {
                apply(event.matches ? "dark" : "light");
            }
        };
        if (media.addEventListener) {
            media.addEventListener("change", onSystemChange);
        } else if (media.addListener) {
            media.addListener(onSystemChange);
        }
    }

    /* Keep several open tabs in sync. */
    window.addEventListener("storage", function (event) {
        if (event.key === STORAGE_KEY) {
            apply(readStored() || systemTheme());
        }
    });
})();
