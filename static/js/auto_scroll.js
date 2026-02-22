// document.addEventListener("DOMContentLoaded", () => {
//   const row = document.getElementById("trendingRow");

//   if (!row) return;

//   // Clone movie cards once for seamless loop
//   row.innerHTML += row.innerHTML;

//   let speed = 0.5; // adjust speed (0.3 slow | 1 fast)

//   function infiniteScroll() {
//     row.scrollLeft += speed;

//     // Reset scroll when half is reached
//     if (row.scrollLeft >= row.scrollWidth / 2) {
//       row.scrollLeft = 0;
//     }

//     requestAnimationFrame(infiniteScroll);
//   }

//   infiniteScroll();
// });
document.addEventListener("DOMContentLoaded", () => {

  function enableInfiniteScroll(rowId, speed = 0.5) {
    const row = document.getElementById(rowId);
    if (!row) return;

    // Duplicate content for seamless loop
    row.innerHTML += row.innerHTML;

    function scroll() {
      row.scrollLeft += speed;

      if (row.scrollLeft >= row.scrollWidth / 2) {
        row.scrollLeft = 0;
      }

      requestAnimationFrame(scroll);
    }

    scroll();
  }

  // 🔥 Enable auto-scroll for all sections
  enableInfiniteScroll("trendingRow", 0.6);
  enableInfiniteScroll("comedyRow", 0.4);
  enableInfiniteScroll("thrillerRow", 0.45);
  enableInfiniteScroll("suspenseRow", 0.45);
  enableInfiniteScroll("horrorRow", 0.4);

});

// ===== Highlight active genre while scrolling =====
document.addEventListener("DOMContentLoaded", () => {
  const sections = document.querySelectorAll(".section-title[id]");
  const genreLinks = document.querySelectorAll(".footer-genres a");

  function onScroll() {
    let currentSection = "";

    sections.forEach(section => {
      const sectionTop = section.offsetTop - 150;
      if (window.scrollY >= sectionTop) {
        currentSection = section.getAttribute("id");
      }
    });

    genreLinks.forEach(link => {
      link.classList.remove("active");
      if (link.dataset.section === currentSection) {
        link.classList.add("active");
      }
    });
  }

  window.addEventListener("scroll", onScroll);
});
