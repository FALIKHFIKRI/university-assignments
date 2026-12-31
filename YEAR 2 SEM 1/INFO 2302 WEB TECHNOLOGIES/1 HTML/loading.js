document.addEventListener("DOMContentLoaded", function () {
    // This code runs when the DOM is fully loaded

    document.addEventListener("click", function (event) {
        const loadingScreen = document.getElementById("loading");
        // Check if the click event happened inside the loading screen
        if (event.target === loadingScreen) {
            // Redirect the user to the home screen
            window.location.href = "../CSS01Activities/introcss.html"; // Replace with the actual URL
        }
    });
});