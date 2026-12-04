// Collapse empty ad slots: 8 seconds after page load, hide any
// .ad-slot that contains no iframe with a height greater than 0
// (i.e. the ad network filled nothing into it).
setTimeout(function () {
  document.querySelectorAll(".ad-slot").forEach(function (slot) {
    var filled = false;
    slot.querySelectorAll("iframe").forEach(function (frame) {
      if (frame.getBoundingClientRect().height > 0 || frame.offsetHeight > 0) {
        filled = true;
      }
    });
    if (!filled) {
      slot.style.display = "none";
    }
  });
}, 8000);
