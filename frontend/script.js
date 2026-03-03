document.getElementById("studentForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const loading = document.getElementById("loading");
    const resultDiv = document.getElementById("result");

    loading.classList.remove("hidden");
    resultDiv.classList.add("hidden");

    const data = {
        name: document.getElementById("name").value,
        grade: document.getElementById("grade").value,
        subject: document.getElementById("subject").value,
        goal: document.getElementById("goal").value,
        preference: document.getElementById("preference").value,
        feedback: document.getElementById("feedback").value
    };

    const response = await fetch("http://127.0.0.1:5000/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    loading.classList.add("hidden");
    resultDiv.classList.remove("hidden");

    resultDiv.innerHTML = `
        <h3>📘 Recommended Course</h3>
        <p><strong>${result.course}</strong></p>
        <p>⏳ Duration: ${result.duration || "Not specified"}</p>
        <p>⭐ Priority: ${result.priority || ""}</p>
        <p>📚 Resources: ${result.resources ? result.resources.join(", ") : ""}</p>
    `;
    if (data.video_url) {
    document.getElementById("videoContainer").innerHTML =
        `<iframe width="560" height="315"
        src="${data.video_url}"
        frameborder="0"
        allowfullscreen></iframe>`;
}
});