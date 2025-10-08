document.addEventListener("DOMContentLoaded", function () {
    console.log("Admin Home Loaded!");

    // Example: Display a greeting message dynamically
    let adminGreeting = document.getElementById("admin-greeting");
    if (adminGreeting) {
        adminGreeting.textContent = "Welcome, Admin!";
    }
});
