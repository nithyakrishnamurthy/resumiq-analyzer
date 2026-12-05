// analyze.js - upload page: file check, file name display, loading overlay.
const form = document.getElementById("analyzeForm");
const input = document.getElementById("resume");
const errBox = document.getElementById("clientError");
const MAX = 5 * 1024 * 1024;

function showError(msg) { errBox.textContent = msg; errBox.hidden = false; }

input.addEventListener("change", () => {
  const f = input.files[0];
  document.getElementById("fileName").textContent = f ? f.name : "Choose a resume file";
  input.closest(".drop").classList.toggle("has", !!f);
  errBox.hidden = true;
});

form.addEventListener("submit", (e) => {
  const f = input.files[0];
  if (!f) { e.preventDefault(); return showError("Please choose a resume file."); }
  if (!/\.(pdf|docx)$/i.test(f.name)) { e.preventDefault(); return showError("Only PDF and DOCX files are allowed."); }
  if (f.size > MAX) { e.preventDefault(); return showError("File is too large. Maximum size is 5 MB."); }
  // All good: the form submits normally to /analyze. Show the stages while the server works.
  document.getElementById("analyzeBtn").disabled = true;
  document.getElementById("overlay").hidden = false;
});
