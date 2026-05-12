const mobileMenu = document.getElementById('mobile-menu'); // hamburger
const sidebarWrapper = document.querySelector('aside');    // entire sidebar


mobileMenu.addEventListener('click', () => {
  mobileMenu.classList.toggle('is-active');
  sidebarWrapper.classList.toggle('active');
});


// Open sidebar
// mobileMenu.addEventListener('click', () => {
//   mobileMenu.classList.toggle('is-active');  // hamburger animation
//   if (sidebarWrapper.style.display === 'block') {
//         sidebarWrapper.style.display = 'none';  
// } else {
//         sidebarWrapper.style.display = 'block';      // show sidebar
//     }
// });


// This is for upload csv
let upload_csv = document.getElementById("upload_csv");

function openupload_csv(){
  upload_csv.classList.add("open-upload_csv");
}

function closeupload_csv(){
  upload_csv.classList.remove("open-upload_csv");
}
