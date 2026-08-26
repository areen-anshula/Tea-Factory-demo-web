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

    // Intersection Observer for scroll animations
    const observerOptions = {
        root: null,
        rootMargin: "0px",
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('show');
                observer.unobserve(entry.target); // Only animate once
            }
        });
    }, observerOptions);

    document.querySelectorAll('.range-card-animate, .reception-animate-left, .reception-animate-right').forEach(el => {
        observer.observe(el);
    });

    // Hide scroll indicator once scrolled
    const scrollIndicator = document.querySelector('.scroll-indicator');
    if (scrollIndicator) {
        window.addEventListener("scroll", function hideIndicator() {
            if (window.scrollY > 10) {
                scrollIndicator.classList.add('hidden');
                window.removeEventListener("scroll", hideIndicator); // Removes itself to only run once
            }
        });
    }
});

