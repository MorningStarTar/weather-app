document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("search-form");
  const overlay = document.getElementById("loading-overlay");
  const detailButton = document.getElementById("detail-button");
  const detailOverlay = document.getElementById("detail-overlay");
  const detailClose = document.getElementById("detail-close");
  const detailCard = document.getElementById("detail-card");

  if (form && overlay) {
    form.addEventListener("submit", function () {
      overlay.classList.add("visible");
    });
  }

  if (detailButton && detailOverlay && detailClose && detailCard) {
    detailButton.addEventListener("click", function () {
      detailOverlay.classList.add("visible");
    });

    detailClose.addEventListener("click", function () {
      detailOverlay.classList.remove("visible");
    });

    detailOverlay.addEventListener("click", function (event) {
      if (!detailCard.contains(event.target)) {
        detailOverlay.classList.remove("visible");
      }
    });
  }
});
