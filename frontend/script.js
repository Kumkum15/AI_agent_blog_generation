const API_URL = "http://127.0.0.1:8000";

const broadInput = document.getElementById("broadTopic");
const fetchBtn = document.getElementById("fetchBtn");
const topicList = document.getElementById("topicsContainer");
const finalInput = document.getElementById("finalTopic");
const blogOutput = document.getElementById("blogOutput");
const feedbackInput = document.getElementById("feedbackInput");
const editorSection = document.getElementById("editorSection");
const statusBox = document.getElementById("statusBox");
const trendingBtn = document.getElementById("trendingBtn");
const customBtn = document.getElementById("customBtn");
const trendingSection = document.getElementById("trendingSection");
const finalSection = document.getElementById("finalSection");


function setStatus(msg) {
    statusBox.innerText = msg;
}

trendingBtn.addEventListener("click", () => {
    trendingSection.classList.remove("hidden");
    finalSection.classList.add("hidden");
    editorSection.classList.add("hidden");
    setStatus("🔥 Enter a keyword to discover trending topics.");
});

customBtn.addEventListener("click", () => {
    trendingSection.classList.add("hidden");
    finalSection.classList.remove("hidden");
    editorSection.classList.add("hidden");
    setStatus("✍️ Enter your blog topic to begin.");
});


fetchBtn.addEventListener("click", async () => {
    const keyword = broadInput.value.trim();
    if (!keyword) return alert("Enter a broad topic first!");

    setStatus("Searching trending topics...");

    const response = await fetch(`${API_URL}/trends`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ keyword })
    });

    const topics = await response.json();

    topicList.innerHTML = "";

    topics.forEach(topic => {
        const div = document.createElement("div");
        div.className = "topic-item";
        div.innerText = topic;

        div.onclick = () => {
            finalInput.value = topic;
        };

        topicList.appendChild(div);
    });

    finalSection.classList.remove("hidden");
    setStatus("✅ Topic selected. Ready to generate your blog ✨");
});



async function generateBlog() {
    const topic = finalInput.value.trim();
    if (!topic) return alert("Select a final topic!");

    setStatus("🧠 Generating your SEO blog... please wait...");

    const response = await fetch(`${API_URL}/generate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic })
    });

    const data = await response.json();
    blogOutput.innerText = data.blog;

    editorSection.classList.remove("hidden");
    setStatus("✅ Blog generation complete! Ready for review 🎉 Want any changes?");
}


async function reviseBlog() {
    const feedback = feedbackInput.value.trim();
    if (!feedback) return alert("Enter feedback!");

    setStatus("✍️ Updating blog with your changes...");

    const response = await fetch(`${API_URL}/revise`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ feedback })
    });

    const data = await response.json();
    blogOutput.innerText = data.revised_blog;

    setStatus("Updated. Publish if satisfied.");
}


async function publishBlog() {
    setStatus("Publishing...");

    const response = await fetch(`${API_URL}/publish`, {
        method: "POST"
    });

    const data = await response.json();
    alert(data.message);

    setStatus("🚀 Blog published successfully!");
}

document.getElementById("generateBtn").addEventListener("click", generateBlog);
document.getElementById("reviseBtn").addEventListener("click", reviseBlog);
document.getElementById("publishBtn").addEventListener("click", publishBlog);