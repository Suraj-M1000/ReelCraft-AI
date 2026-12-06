
// ========================================
// REELCRAFT AI - CREATE PAGE
// ========================================

const fileInputs = document.getElementById("fileInputs");
const addFileBtn = document.getElementById("addFileBtn");
const createForm = document.getElementById("myDropzone");
const narrationInput = document.getElementById("textInput");
const submitBtn = document.getElementById("submitBtn");
const formStatus = document.getElementById("formStatus");

let fileCounter = 2;


// ---------- Add Image Input ----------

function addFileInput() {
    const inputGroup = document.createElement("div");
    inputGroup.className = "file-input-group";

    inputGroup.innerHTML = `
        <input
            type="file"
            name="file${fileCounter}"
            class="file-input"
            accept=".png,.jpg,.jpeg"
            aria-label="Choose image ${fileCounter}"
        >

        <button
            type="button"
            class="remove-file-btn"
            aria-label="Remove image input"
        >
            ×
        </button>
    `;

    fileInputs.appendChild(inputGroup);
    fileCounter++;
}


// ---------- Remove Image Input ----------

function removeFileInput(button) {
    const inputGroup = button.closest(".file-input-group");

    if (inputGroup) {
        inputGroup.remove();
    }
}


// ---------- Button Events ----------

addFileBtn.addEventListener("click", addFileInput);

fileInputs.addEventListener("click", function (event) {
    const removeBtn = event.target.closest(".remove-file-btn");

    if (removeBtn && !removeBtn.disabled) {
        removeFileInput(removeBtn);
    }
});


// ---------- Form Validation ----------

createForm.addEventListener("submit", function (event) {
    formStatus.textContent = "";

    const selectedFiles = Array.from(
        fileInputs.querySelectorAll('input[type="file"]')
    ).flatMap(input => Array.from(input.files));

    const narration = narrationInput.value.trim();

    // Check image selection
    if (selectedFiles.length === 0) {
        event.preventDefault();
        formStatus.textContent = "Please select at least one image.";
        return;
    }

    // Check narration
    if (!narration) {
        event.preventDefault();
        formStatus.textContent = "Please enter your narration.";
        narrationInput.focus();
        return;
    }

    // Check allowed image extensions
    const allowedExtensions = ["png", "jpg", "jpeg"];

    for (const file of selectedFiles) {
        const extension = file.name.split(".").pop().toLowerCase();

        if (!allowedExtensions.includes(extension)) {
            event.preventDefault();
            formStatus.textContent =
                `Unsupported image format: ${file.name}`;
            return;
        }
    }

    // Check duplicate filenames
    const filenames = selectedFiles.map(
        file => file.name.toLowerCase()
    );

    if (new Set(filenames).size !== filenames.length) {
        event.preventDefault();
        formStatus.textContent =
            "Please remove duplicate image filenames.";
        return;
    }

    // Prevent accidental double submission
    submitBtn.disabled = true;
    submitBtn.textContent = "Uploading...";
});


// ---------- Clear Status on Changes ----------

fileInputs.addEventListener("change", function () {
    formStatus.textContent = "";
});

narrationInput.addEventListener("input", function () {
    formStatus.textContent = "";
});
