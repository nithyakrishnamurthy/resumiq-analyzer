// main.js - small scripts shared by all pages.

// 1. Add a soft border to the navbar after the page is scrolled.
const nav = document.getElementById("nav");
if (nav) {
  window.addEventListener("scroll", () => {
    nav.classList.toggle("scrolled", window.scrollY > 10);
  });
}

// 2. Landing page: light up the analysis stages one by one, in a loop.
const stages = document.querySelectorAll("#stageList li");
if (stages.length) {
  let i = 0;
  const step = () => {
    stages.forEach((li, n) => li.classList.toggle("active", n === i));
    i = (i + 1) % stages.length;
  };
  step();
  setInterval(step, 1500);
}
