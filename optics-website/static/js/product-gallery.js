document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("[data-product-gallery]").forEach((gallery) => {
        const mainImage = gallery.querySelector("#product-main-image");
        const caption = gallery.querySelector("[data-gallery-caption]");
        const thumbnails = gallery.querySelectorAll(".product-thumbnail");

        if (!mainImage || !thumbnails.length) return;

        thumbnails.forEach((thumbnail) => {
            thumbnail.addEventListener("click", () => {
                const imageUrl = thumbnail.dataset.image;
                if (!imageUrl) return;

                mainImage.src = imageUrl;
                mainImage.removeAttribute("srcset");

                if (caption) {
                    caption.textContent = thumbnail.dataset.caption || "";
                    caption.hidden = !caption.textContent;
                }

                thumbnails.forEach((item) => {
                    item.classList.remove("active");
                    item.removeAttribute("aria-current");
                });

                thumbnail.classList.add("active");
                thumbnail.setAttribute("aria-current", "true");
            });
        });
    });
});
