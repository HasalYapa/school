/* =========================================
   FUNCTION: confirmDelete
   Purpose: Shows a popup to confirm deletion
   Returns: true if user clicks OK, false otherwise
   ========================================= */
function confirmDelete() {
    return confirm("Are you sure you want to delete this student? This action cannot be undone.");
}

/* =========================================
   FUNCTION: validateForm
   Purpose: Checks if required fields are empty
   Used in: Login, Add Student, Edit Student
   ========================================= */
function validateForm() {
    // Get all input elements inside the form
    var inputs = document.getElementsByTagName("input");
    
    for (var i = 0; i < inputs.length; i++) {
        // If an input is required and empty
        if (inputs[i].value.trim() === "") {
            alert("Please fill in all fields.");
            inputs[i].focus(); // Highlight the empty field
            return false; // Stop form submission
        }
    }
    return true; // Allow form submission
}
