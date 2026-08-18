// Custom JS for interactions, if needed later
document.addEventListener("DOMContentLoaded", function () {
    console.log("Custom JS loaded");

    // Dynamic Navbar Scroll Effect
    const navbar = document.getElementById("main-navbar");
    if (navbar) {
        window.addEventListener("scroll", function () {
            if (window.scrollY > 5) {
                navbar.classList.add("solid-nav");
                navbar.classList.remove("transparent-nav");
            } else {
                navbar.classList.add("transparent-nav");
                navbar.classList.remove("solid-nav");
            }
        });
    }
});
