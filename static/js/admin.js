function toggleAdminMenu() {
  document.getElementById("adminDropdown").classList.toggle("show");
}

document.addEventListener("click", function (e) {
  const menu = document.getElementById("adminMenu");
  const dropdown = document.getElementById("adminDropdown");

  if (!menu.contains(e.target)) {
    dropdown.classList.remove("show");
  }
});
