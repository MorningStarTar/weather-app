document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("search-form");
  const overlay = document.getElementById("loading-overlay");

  if (!form || !overlay) {
    return;
  }

  form.addEventListener("submit", function () {
    overlay.classList.add("visible");
  });
});
