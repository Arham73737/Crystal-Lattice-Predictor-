// Function to reset individual input fields
function resetInput(inputId) {
    document.getElementById(inputId).value = '';
  }
  
  // Function to check lattice prediction
  function checkLattice() {
    const inputs = document.querySelectorAll('input');
    let isValid = true;
  
    inputs.forEach(input => {
      if (!input.value.trim()) {
        alert(`${input.placeholder} is required.`);
        isValid = false;
      }
    });
  
    if (isValid) {
      alert("Lattice structure prediction completed successfully!");
    }
  }
  