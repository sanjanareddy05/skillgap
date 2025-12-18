const express = require("express");
const axios = require("axios");
const path = require("path");

const app = express();
app.use(express.json());

// ✅ FIXED STATIC PATH
app.use("/static", express.static(path.join(__dirname, "../frontend/static")));

app.get("/", (req, res) => {
  res.sendFile(path.join(__dirname, "../frontend/templates/index.html"));
});

app.post("/api/recommend", async (req, res) => {
  try {
    const { skills, role } = req.body;

    // skills is already an array — DO NOT split
    const response = await axios.post("http://127.0.0.1:5001/recommend", {
      skills: skills,
      role: role
    });

    res.json(response.data);
  } catch (err) {
    console.error("ML SERVICE ERROR:", err.message);
    res.status(500).json({ error: "ML service not reachable" });
  }
});


app.listen(5000, () => console.log("Node backend running on 5000"));
