/**
 * Metro site — shared interactivity for homepage + interior pages.
 * Mobile nav only; Start-a-Project CTAs now link out to the Microsoft Form.
 */
(function () {
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector("#primary-nav");
  const yearEl = document.querySelector("#year");

  if (yearEl) {
    yearEl.textContent = String(new Date().getFullYear());
  }

  // --- Mobile nav ---
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("is-open", !open);
    });

    nav.querySelectorAll(".has-dropdown > .nav-link").forEach((link) => {
      link.addEventListener("click", (event) => {
        if (window.matchMedia("(max-width: 900px)").matches) {
          event.preventDefault();
          link.parentElement.classList.toggle("is-open");
        }
      });
    });

    // Close drawer after any in-nav destination click on small screens
    nav.querySelectorAll("a").forEach((anchor) => {
      anchor.addEventListener("click", () => {
        if (!window.matchMedia("(max-width: 900px)").matches) return;
        if (anchor.parentElement.classList.contains("has-dropdown")) return;
        toggle.setAttribute("aria-expanded", "false");
        nav.classList.remove("is-open");
      });
    });
  }
})();
