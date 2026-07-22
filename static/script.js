console.log("JavaScript Loaded!");

const checkboxes = document.querySelectorAll("input[type='checkbox']");
const progressBar = document.getElementById("progressBar");
const percentage = document.getElementById("percentage");

console.log("Checkboxes found:", checkboxes.length);

function updateProgress() {

    let completed = 0;

    checkboxes.forEach(function(box) {
        if (box.checked) {
            completed++;
        }
    });

    let progress = (completed / checkboxes.length) * 100;

    console.log("Completed:", completed);
    console.log("Progress:", progress);

    progressBar.value = progress;
    percentage.textContent = Math.round(progress) + "% Completed";
}

let time = 25 * 60;
let timer;

function startTimer() {

    clearInterval(timer);

    timer = setInterval(function () {

        let minutes = Math.floor(time / 60);
        let seconds = time % 60;

        document.getElementById("timer").innerHTML =
            String(minutes).padStart(2, '0') + ":" +
            String(seconds).padStart(2, '0');

        if (time <= 0) {

            clearInterval(timer);

            alert("🎉 Study Session Complete!");

        }

        time--;

    }, 1000);

}

function resetTimer() {

    clearInterval(timer);

    time = 25 * 60;

    document.getElementById("timer").innerHTML = "25:00";

}
function toggleTheme() {
    document.body.classList.toggle("dark");
}
checkboxes.forEach(function(box) {
    box.addEventListener("change", updateProgress);
});