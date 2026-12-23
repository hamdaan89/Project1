const form = document.getElementById("birthdayForm");
const resultSection = document.getElementById("resultSection");
const squareElement = document.getElementById("magicSquare");
const errorMessage = document.getElementById("errorMessage");
const generateBtn = document.getElementById("generateBtn");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    errorMessage.textContent = "";
    resultSection.classList.add("hidden");
    generateBtn.disabled = true;
    generateBtn.textContent = "Generating...";

    const payload = {
        day: document.getElementById("day").value,
        month: document.getElementById("month").value,
        year: document.getElementById("year").value
    };

    try {
        const response = await fetch("/api/magic-square", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Something went wrong.");
        }

        squareElement.innerHTML = "";

        data.square.forEach((row, rowIndex) => {
            row.forEach((number) => {
                const cell = document.createElement("div");
                cell.className = "cell" + (rowIndex === 0 ? " first-row" : "");
                cell.textContent = number;
                squareElement.appendChild(cell);
            });
        });

        document.getElementById("magicSum").textContent = data.magic_sum;
        document.getElementById("dateBadge").textContent =
            `${String(payload.day).padStart(2, "0")}/` +
            `${String(payload.month).padStart(2, "0")}/${payload.year}`;

        resultSection.classList.remove("hidden");
        resultSection.scrollIntoView({ behavior: "smooth", block: "start" });
    } catch (error) {
        errorMessage.textContent = error.message;
    } finally {
        generateBtn.disabled = false;
        generateBtn.textContent = "Generate My Magic Square";
    }
});
