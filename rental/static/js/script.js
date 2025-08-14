document.addEventListener('DOMContentLoaded', function() {
  console.log("script.js loaded");

  // ----- Image Slider Functionality -----
  let slideIndex = 0;
  function showSlides() {
    let slides = document.getElementsByClassName("slide");
    if (slides.length === 0) {
      return; // No slides found; exit function.
    }
    // Hide all slides
    for (let i = 0; i < slides.length; i++) {
      slides[i].style.display = "none";
    }
    slideIndex++;
    if (slideIndex > slides.length) { 
      slideIndex = 1; 
    }
    slides[slideIndex - 1].style.display = "block";
    setTimeout(showSlides, 3000); // Change image every 3 seconds
  }
  showSlides();

  // ----- Attach Event Listeners for Booking Modal Buttons -----
  document.querySelectorAll('.rent-now').forEach(function(button) {
    button.addEventListener('click', function() {
      let carId = button.getAttribute('data-car-id');
      let pricePerHour = parseFloat(button.getAttribute('data-price-per-hour'));
      openBookingPopup(carId, pricePerHour);
    });
  });

  // ----- Attach Event Listener for Filter Button -----
  let filterBtn = document.querySelector('.filter-btn');
  if (filterBtn) {
    filterBtn.addEventListener('click', function() {
      openFilterPopup();
    });
  }

  // ----- Attach Event Listeners for Rating Modal Buttons -----
  document.querySelectorAll('.rate-this-car').forEach(function(button) {
    button.addEventListener('click', function() {
      let carId = button.getAttribute('data-car-id');
      openRatingPopup(carId);
    });
  });

  // ----- Booking Popup Functions -----
  window.openBookingPopup = function(carId, pricePerHour) {
    console.log("openBookingPopup called for carId:", carId, "with pricePerHour:", pricePerHour);
    let modal = document.getElementById('bookingModal');
    if (!modal) {
      console.error("Booking modal element not found!");
      return;
    }
    modal.style.display = "block";
    
    let modalCarId = document.getElementById('modalCarId');
    if (modalCarId) { modalCarId.value = carId; }
    
    let bookingForm = document.getElementById('bookingForm');
    if (bookingForm) { bookingForm.action = '/book_car/' + carId + '/'; }
    
    let durationInput = document.getElementById('duration');
    if (durationInput) { durationInput.value = ''; }
    let dateInput = document.getElementById('date');
    if (dateInput) { dateInput.value = ''; }
    let costDisplay = document.getElementById('costDisplay');
    if (costDisplay) { costDisplay.innerText = "Total Cost: $0.00"; }
    
    if (durationInput) {
      durationInput.oninput = function() {
        let duration = parseFloat(this.value);
        if (!isNaN(duration)) {
          let baseCost = duration * pricePerHour;
          let totalCost = baseCost + (baseCost * 0.10); // 10% tax
          if (costDisplay) { costDisplay.innerText = "Total Cost: $" + totalCost.toFixed(2); }
        } else {
          if (costDisplay) { costDisplay.innerText = "Total Cost: $0.00"; }
        }
      };
    }
  };

  window.closeBookingPopup = function() {
    let modal = document.getElementById('bookingModal');
    if (modal) { modal.style.display = "none"; }
  };

  // ----- Filter Popup Functions -----
  window.openFilterPopup = function() {
    let modal = document.getElementById('filterModal');
    if (!modal) { console.error("Filter modal element not found!"); return; }
    modal.style.display = "block";
  };

  window.closeFilterPopup = function() {
    let modal = document.getElementById('filterModal');
    if (modal) { modal.style.display = "none"; }
  };

  // ----- Rating Popup Functions -----
  window.openRatingPopup = function(carId) {
    console.log("openRatingPopup called for carId:", carId);
    let modal = document.getElementById('ratingModal');
    if (!modal) { console.error("Rating modal element not found!"); return; }
    modal.style.display = "block";
    
    let ratingForm = document.getElementById('ratingForm');
    if (ratingForm) { ratingForm.action = '/rate_car/' + carId + '/'; }
  };

  window.closeRatingPopup = function() {
    let modal = document.getElementById('ratingModal');
    if (modal) { modal.style.display = "none"; }
  };

  // ----- Attach Event Listeners to Close Buttons -----
  document.querySelectorAll('.booking-close').forEach(function(el) {
    el.addEventListener('click', closeBookingPopup);
  });
  document.querySelectorAll('.filter-close').forEach(function(el) {
    el.addEventListener('click', closeFilterPopup);
  });
  document.querySelectorAll('.rating-close').forEach(function(el) {
    el.addEventListener('click', closeRatingPopup);
  });

  // ----- Global Click Handler for Closing Modals -----
  window.addEventListener('click', function(event) {
    let bookingModal = document.getElementById('bookingModal');
    let filterModal = document.getElementById('filterModal');
    let ratingModal = document.getElementById('ratingModal');
    if (bookingModal && event.target === bookingModal) {
      bookingModal.style.display = "none";
    }
    if (filterModal && event.target === filterModal) {
      filterModal.style.display = "none";
    }
    if (ratingModal && event.target === ratingModal) {
      ratingModal.style.display = "none";
    }
  });
});
