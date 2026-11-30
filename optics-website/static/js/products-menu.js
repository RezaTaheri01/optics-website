/* Accessible behavior for the Products details dropdown. */
(() => {
    const header = document.querySelector(".site-header");
    const menus = document.querySelectorAll(".products-menu");
    if (!header || !menus.length) return;

    const updatePanelPosition = () => {
        const headerBottom = header.getBoundingClientRect().bottom;
        document.documentElement.style.setProperty(
            "--products-menu-top",
            `${Math.max(8, headerBottom + 8)}px`
        );
    };

    menus.forEach((menu) => {
        menu.addEventListener("toggle", () => {
            if (menu.open) updatePanelPosition();
        });

        menu.addEventListener("click", (event) => {
            const clickedLink = event.target.closest(".products-menu-panel a");
            if (clickedLink) menu.open = false;
        });
    });

    document.addEventListener("click", (event) => {
        menus.forEach((menu) => {
            if (menu.open && !menu.contains(event.target)) menu.open = false;
        });
    });

    document.addEventListener("keydown", (event) => {
        if (event.key !== "Escape") return;
        menus.forEach((menu) => {
            if (!menu.open) return;
            menu.open = false;
            menu.querySelector("summary")?.focus();
        });
    });

    window.addEventListener("resize", updatePanelPosition, { passive: true });
    window.addEventListener("scroll", updatePanelPosition, { passive: true });
})();
