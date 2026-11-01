"use strict";

// Home page behaviour:
//   1. Show Log in / Register to visitors, and Open Assistant + the account
//      menu to signed-in users.
//   2. Open and close the account menu.
//   3. Highlight the section you are reading in the header.
//
// Logout itself is handled by auth.js, which attaches window.logoutUser()
// to #logout-button.

document.addEventListener("DOMContentLoaded", () => {
    const toggle = document.getElementById("account-toggle");
    const dropdown = document.getElementById("account-dropdown");
    const usernameElement = document.getElementById("navbar-username");
    const avatarElement = document.getElementById("user-avatar");

    // Visitors are the default. CSS switches on body[data-auth="user"].
    document.body.dataset.auth = "guest";

    // ---------- 1. Who is signed in? ----------
    // Plain fetch on purpose: a 401/403 here just means "visitor", and the
    // APIClient helper would redirect them to the login page.
    async function checkSession() {
        try {
            const response = await fetch("/api/me/", {
                method: "GET",
                credentials: "same-origin",
                headers: { "Accept": "application/json" }
            });

            if (!response.ok) return;

            const user = await response.json();
            const name = (user && user.username) || "Account";

            document.body.dataset.auth = "user";

            if (usernameElement) usernameElement.textContent = name;
            if (avatarElement) avatarElement.textContent = name.charAt(0).toUpperCase();
        } catch (error) {
            // Network problem: keep showing the visitor buttons.
        }
    }

    // ---------- 2. Account menu ----------
    function setOpen(open) {
        if (!dropdown || !toggle) return;
        dropdown.hidden = !open;
        toggle.setAttribute("aria-expanded", String(open));
    }

    if (toggle && dropdown) {
        toggle.addEventListener("click", () => setOpen(dropdown.hidden));

        document.addEventListener("click", event => {
            if (!event.target.closest(".account-menu")) setOpen(false);
        });

        document.addEventListener("keydown", event => {
            if (event.key === "Escape" && !dropdown.hidden) {
                setOpen(false);
                toggle.focus();
            }
        });
    }

    // ---------- 3. Highlight the current section in the header ----------
    const links = [...document.querySelectorAll('.top-nav a[href^="#"]')];

    if ("IntersectionObserver" in window && links.length) {
        const byId = new Map(
            links.map(link => [link.getAttribute("href").slice(1), link])
        );

        const observer = new IntersectionObserver(entries => {
            entries.forEach(entry => {
                if (!entry.isIntersecting) return;

                links.forEach(link => link.classList.remove("active"));

                const link = byId.get(entry.target.id);
                if (link) link.classList.add("active");
            });
        }, { rootMargin: "-35% 0px -55% 0px" });

        byId.forEach((link, id) => {
            const section = document.getElementById(id);
            if (section) observer.observe(section);
        });
    }

    checkSession();
});