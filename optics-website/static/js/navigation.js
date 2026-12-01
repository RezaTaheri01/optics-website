/**
 * Header behaviour: mobile drawer, products mega menu, language menu,
 * search panel and the "scrolled" header state.
 * Everything degrades gracefully: without JS the mega menu opens on hover,
 * the language menu is a native <details>, and search links to /search/.
 */
(function () {
    "use strict";

    var header = document.querySelector("[data-site-header]");
    if (!header) {
        return;
    }

    var root = document.documentElement;
    var nav = header.querySelector("[data-primary-nav]");
    var menuToggle = header.querySelector("[data-menu-toggle]");
    var backdrop = document.querySelector("[data-nav-backdrop]");
    var megaItem = header.querySelector("[data-mega]");
    var megaToggle = header.querySelector("[data-mega-toggle]");
    var langMenu = header.querySelector("[data-lang-menu]");
    var searchToggle = header.querySelector("[data-search-toggle]");
    var searchPanel = header.querySelector("[data-header-search]");
    var searchClose = header.querySelector("[data-search-close]");
    var desktop = window.matchMedia("(min-width: 1024px)");

    /* ---------- Mobile drawer ---------- */
    function setMenu(open) {
        if (!nav || !menuToggle) {
            return;
        }
        nav.classList.toggle("is-open", open);
        header.classList.toggle("is-menu-open", open);
        root.classList.toggle("nav-open", open);
        menuToggle.setAttribute("aria-expanded", open ? "true" : "false");
        var label = menuToggle.getAttribute(open ? "data-label-close" : "data-label-open");
        if (label) {
            menuToggle.setAttribute("aria-label", label);
        }
        if (backdrop) {
            backdrop.hidden = !open;
        }
        if (open) {
            setSearch(false);
            var first = nav.querySelector("a, button");
            if (first) {
                first.focus({ preventScroll: true });
            }
        }
    }

    function menuIsOpen() {
        return nav && nav.classList.contains("is-open");
    }

    if (menuToggle) {
        menuToggle.addEventListener("click", function () {
            setMenu(!menuIsOpen());
        });
    }

    if (backdrop) {
        backdrop.addEventListener("click", function () {
            setMenu(false);
        });
    }

    var onBreakpoint = function (event) {
        if (event.matches) {
            setMenu(false);
        }
        setMega(false);
    };
    if (desktop.addEventListener) {
        desktop.addEventListener("change", onBreakpoint);
    } else if (desktop.addListener) {
        desktop.addListener(onBreakpoint);
    }

    /* ---------- Mega menu ---------- */
    function setMega(open) {
        if (!megaItem || !megaToggle) {
            return;
        }
        megaItem.classList.toggle("is-open", open);
        megaToggle.setAttribute("aria-expanded", open ? "true" : "false");
    }

    if (megaToggle) {
        megaToggle.addEventListener("click", function () {
            setMega(!megaItem.classList.contains("is-open"));
        });

        /* Hover state is CSS-only; mirror it in aria-expanded on desktop. */
        megaItem.addEventListener("mouseenter", function () {
            if (desktop.matches) {
                megaToggle.setAttribute("aria-expanded", "true");
            }
        });
        megaItem.addEventListener("mouseleave", function () {
            if (desktop.matches && !megaItem.classList.contains("is-open")) {
                megaToggle.setAttribute("aria-expanded", "false");
            }
        });

        /* Close when focus leaves the menu (keyboard users). */
        megaItem.addEventListener("focusout", function (event) {
            if (desktop.matches && event.relatedTarget && !megaItem.contains(event.relatedTarget)) {
                setMega(false);
            }
        });

        /* Hovering or focusing a category switches the preview panel. */
        var categoryLinks = megaItem.querySelectorAll("[data-mega-category]");
        var panels = megaItem.querySelectorAll("[data-mega-panel-index]");
        var activate = function (index) {
            categoryLinks.forEach(function (link) {
                link.classList.toggle("is-active", link.getAttribute("data-mega-category") === index);
            });
            panels.forEach(function (panel) {
                panel.classList.toggle("is-active", panel.getAttribute("data-mega-panel-index") === index);
            });
        };
        categoryLinks.forEach(function (link) {
            var index = link.getAttribute("data-mega-category");
            link.addEventListener("mouseenter", function () { activate(index); });
            link.addEventListener("focus", function () { activate(index); });
        });
    }

    /* ---------- Language menu (<details>) ---------- */
    if (langMenu) {
        document.addEventListener("click", function (event) {
            if (langMenu.open && !langMenu.contains(event.target)) {
                langMenu.open = false;
            }
        });
    }

    /* ---------- Search panel ---------- */
    function setSearch(open) {
        if (!searchPanel || !searchToggle) {
            return;
        }
        searchPanel.hidden = !open;
        header.classList.toggle("is-search-open", open);
        searchToggle.setAttribute("aria-expanded", open ? "true" : "false");
        if (open) {
            var input = searchPanel.querySelector("input");
            if (input) {
                input.focus();
            }
        }
    }

    if (searchToggle && searchPanel) {
        searchToggle.addEventListener("click", function (event) {
            /* The toggle is a real link to the search page; enhance it into a panel. */
            event.preventDefault();
            if (menuIsOpen()) {
                setMenu(false);
            }
            setSearch(searchPanel.hidden);
        });
    }

    if (searchClose) {
        searchClose.addEventListener("click", function () {
            setSearch(false);
            searchToggle.focus();
        });
    }

    /* ---------- Escape closes whatever is open ---------- */
    document.addEventListener("keydown", function (event) {
        if (event.key !== "Escape") {
            return;
        }
        if (searchPanel && !searchPanel.hidden) {
            setSearch(false);
            searchToggle.focus();
        } else if (megaItem && megaItem.classList.contains("is-open")) {
            setMega(false);
            megaToggle.focus();
        } else if (menuIsOpen()) {
            setMenu(false);
            menuToggle.focus();
        } else if (langMenu && langMenu.open) {
            langMenu.open = false;
            langMenu.querySelector("summary").focus();
        }
    });

    /* Close the mega menu after clicking outside it. */
    document.addEventListener("click", function (event) {
        if (megaItem && megaItem.classList.contains("is-open") && !megaItem.contains(event.target) && desktop.matches) {
            setMega(false);
        }
    });

    /* ---------- Scrolled state ---------- */
    var ticking = false;
    function updateScrolled() {
        header.classList.toggle("is-scrolled", window.scrollY > 8);
        ticking = false;
    }
    window.addEventListener("scroll", function () {
        if (!ticking) {
            ticking = true;
            window.requestAnimationFrame(updateScrolled);
        }
    }, { passive: true });
    updateScrolled();
})();
