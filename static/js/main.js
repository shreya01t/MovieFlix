function toggleProfile() {
  document.getElementById("profileDropdown").classList.toggle("show");
}
document.addEventListener("DOMContentLoaded", () => {
  const row = document.getElementById("trendingRow");
  if (row) {
    row.innerHTML += row.innerHTML;
  }
});
