const API_URL = "https://careermind-ai-saal.onrender.com";

function displayResults(data, resumeInfo = null) {
    const output = document.getElementById("output");
    output.innerHTML = "";

    // Resume information
    if (resumeInfo) {
        const heading = document.createElement("h3");
        heading.textContent = `Resume: ${resumeInfo.filename}`;

        const skills = document.createElement("p");
        skills.textContent =
            `Extracted Skills: ${resumeInfo.extracted_skills.join(", ") || "No known skills detected"}`;

        output.append(heading, skills);
    }

    const recommendations = data.recommendations || [];

    if (recommendations.length === 0) {
        const message = document.createElement("p");
        message.textContent = "No matching skills found. Please enter more skills.";
        output.appendChild(message);
        return;
    }

    recommendations.forEach((item, index) => {
        const card = document.createElement("div");
        card.className = "result-card";

        const title = document.createElement("h3");
        title.textContent = `${index + 1}. ${item.role}`;

        const description = document.createElement("p");
        description.textContent = item.description;

        const score = document.createElement("p");
        score.className = "score";
        score.textContent = `Match Score: ${item.match_score}%`;

        const matched = document.createElement("p");
        matched.textContent =
            `Matched Skills: ${item.matched_skills.join(", ") || "None"}`;

        const missing = document.createElement("p");
        missing.textContent =
            `Skills to Learn: ${item.missing_skills.join(", ") || "None"}`;

        card.append(title, description, score, matched, missing);
        output.appendChild(card);
    });
}


async function recommendCareers() {
    const skillsInput = document.getElementById("skills").value;

    const skills = skillsInput
        .split(",")
        .map(skill => skill.trim())
        .filter(skill => skill.length > 0);

    if (skills.length === 0) {
        alert("Please enter your skills first.");
        return;
    }

    const output = document.getElementById("output");
    output.textContent = "Analyzing your skills...";

    try {
        const response = await fetch(`${API_URL}/careers/recommend`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ skills })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Career recommendation failed.");
        }

        displayResults(data);

    } catch (error) {
        output.textContent = error.message;
        console.error(error);
    }
}


async function analyzeResume() {
    const fileInput = document.getElementById("resume");
    const output = document.getElementById("output");

    if (!fileInput.files.length) {
        alert("Please select a PDF resume.");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    output.textContent = "Analyzing your resume...";

    try {
        const response = await fetch(`${API_URL}/resume/analyze`, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Resume analysis failed.");
        }

        displayResults(data, {
            filename: data.filename,
            extracted_skills: data.extracted_skills
        });

    } catch (error) {
        output.textContent = error.message;
        console.error(error);
    }
}

async function loadHistory() {
    const historyOutput = document.getElementById("history-output");

    historyOutput.textContent = "Loading history...";

    try {
        const response = await fetch(`${API_URL}/history`);
        const data = await response.json();

        if (!response.ok) {
            throw new Error("Could not load history.");
        }

        historyOutput.innerHTML = "";

        if (data.history.length === 0) {
            historyOutput.textContent = "No previous analyses found.";
            return;
        }

        data.history.forEach((item, index) => {
            const card = document.createElement("div");
            card.className = "result-card";

            const title = document.createElement("h3");
            title.textContent = `${index + 1}. ${item.input_type.toUpperCase()} Analysis`;

            const filename = document.createElement("p");
            filename.textContent = item.filename
                ? `Resume: ${item.filename}`
                : "Input: Manual Skills";

            const skills = document.createElement("p");
            skills.textContent = `Skills: ${item.skills.join(", ")}`;

            const date = document.createElement("p");
            date.textContent = `Date: ${item.created_at}`;

            const recommendation = document.createElement("p");
            const topRole = item.recommendations[0];

            recommendation.textContent = topRole
                ? `Top Career: ${topRole.role} (${topRole.match_score}%)`
                : "No recommendations available.";

            card.append(title, filename, skills, date, recommendation);
            historyOutput.appendChild(card);
        });

    } catch (error) {
        historyOutput.textContent = error.message;
    }
}
