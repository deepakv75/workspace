/*
Template Name: Gonft - NFT Marketplace Bootstrap Template
Author: Askbootstrap
Author URI: https://themeforest.net/user/askbootstrap
Version: 0.1
*/

/*
- Live Auctions
- Tooltip
*/

(function($) {
  "use strict"; // Start of use strict
  
    // Live Auctions 
    $(document).ready(function(){
      $('.live-auctions').slick({
          infinite: true,
          slidesToShow: 4,
          slidesToScroll: 1,
          autoplay:true,
          prevArrow:'<i class="bi bi-chevron-left live-left-arrow"></i>',
          nextArrow:'<i class="bi bi-chevron-right live-right-arrow"></i>',

          responsive: [
              {
                breakpoint: 1024,
                settings: {
                  slidesToShow: 2,
                  slidesToScroll: 1,
                  infinite: true,
                  arrows:false,
                }
              },
              {
                breakpoint: 600,
                settings: {
                  slidesToShow: 2,
                  slidesToScroll: 1,
                  arrows:false,
                }
              },
              {
                breakpoint: 480,
                settings: {
                  slidesToShow: 1,
                  slidesToScroll: 1,
                  arrows:false,
                }
              }
              // You can unslick at a given breakpoint now by adding:
              // settings: "unslick"
              // instead of a settings object
            ]
        });
    });

    // Tooltip
    $('[data-toggle="tooltip"]').tooltip();

  
})(jQuery); // End of use strict