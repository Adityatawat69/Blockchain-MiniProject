


document.addEventListener("DOMContentLoaded", function () {
    console.log("Main Home Page Loaded");

    // 🔹 Elements
    const voterBtn = document.querySelector(".voter");
    const adminBtn = document.getElementById("admin-login-btn");
    const loginPopup = document.getElementById("admin-login-popup");
    const closeBtn = document.querySelector(".close-btn");
    const loginForm = document.getElementById("admin-login-form");
    const errorMsg = document.getElementById("error-message");

    // 🔹 Handle Voter Button Click (Redirect)
    voterBtn.addEventListener("click", function () {
        console.log("Redirecting to Voter Home...");
        window.location.href = "{% url 'voter_home' %}";
    });

    // 🔹 Handle Admin Button Click (Show Login Popup)
    adminBtn.addEventListener("click", function () {
        console.log("Admin Button Clicked! Opening Login Popup...");
        loginPopup.style.display = "block";
    });

    // 🔹 Close Popup When '×' Clicked
    closeBtn.addEventListener("click", function () {
        console.log("Closing Login Popup...");
        loginPopup.style.display = "none";
        errorMsg.style.display = "none"; // Hide error message
    });



    loginForm.addEventListener("submit", function (event) {
        event.preventDefault(); // Prevent default form submission

        // Disable submit while the request is in-flight to avoid duplicate requests
        const submitButton = loginForm.querySelector('button[type="submit"]');
        submitButton.disabled = true;
        submitButton.textContent = 'Logging in...';

        const formData = new FormData(loginForm);

        fetch("/admin_login/", {
            method: "POST",
            body: formData,
        })
        .then(response => response.json())  // Convert response to JSON
        .then(data => {
            if (data.success) {
                console.log("Login successful! Redirecting...");
                window.location.href = data.redirect_url;  // Redirect to admin_home
            } else {
                console.log("Login failed: ", data.error);
                // Use the correct element reference (errorMsg) and show message
                errorMsg.textContent = data.error || 'Login failed';
                errorMsg.style.display = "block";
                submitButton.disabled = false;
                submitButton.textContent = 'Login';
            }
        })
        .catch(error => {
            console.error("Error:", error);
            errorMsg.textContent = 'An error occurred';
            errorMsg.style.display = 'block';
            submitButton.disabled = false;
            submitButton.textContent = 'Login';
        });
    });
});
