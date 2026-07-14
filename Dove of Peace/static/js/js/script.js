/* ==========================================
   CHURCH WEBSITE v1.1
========================================== */

const header = document.getElementById("header");

window.addEventListener("scroll", () => {

    if (window.scrollY > 80) {

        header.style.background = "rgba(18,30,60,.92)";
        header.style.boxShadow = "0 15px 40px rgba(0,0,0,.18)";

    } else {

        header.style.background = "rgba(20,30,55,.25)";
        header.style.boxShadow = "none";

    }

});


/* ==========================================
   MOBILE MENU
========================================== */

const menu = document.createElement("div");

menu.className = "mobile-menu";

menu.innerHTML = `

<a href="index.html">Home</a>
<a href="about.html">About</a>
<a href="ministries.html">Ministries</a>
<a href="events.html">Events</a>
<a href="gallery.html">Gallery</a>
<a href="contact.html">Contact</a>

`;

document.body.appendChild(menu);

const overlay = document.createElement("div");

overlay.className = "menu-overlay";

document.body.appendChild(overlay);

const hamburger = document.querySelector(".hamburger");

hamburger.addEventListener("click", () => {

    menu.classList.toggle("active");

    overlay.classList.toggle("active");

});

overlay.addEventListener("click", () => {

    menu.classList.remove("active");

    overlay.classList.remove("active");

});

menu.querySelectorAll("a").forEach(link => {

    link.addEventListener("click", () => {

        menu.classList.remove("active");

        overlay.classList.remove("active");

    });

});