import express from "express";
import cors from "cors";
import multer from "multer";
import axios from "axios";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import csv from "csv-parser";

const app = express();
const upload = multer({ limits: { fileSize: 10 * 1024 * 1024 } });
const currentDir = path.dirname(fileURLToPath(import.meta.url));
const projectRoot = path.resolve(currentDir, "../..");
const jobsPath = path.join(projectRoot, "Dataset", "seed_jobs.csv");
const mlServiceUrl = process.env.ML_SERVICE_URL || "http://127.0.0.1:5001";

app.use(cors());
app.use(express.json({ limit: "2mb" }));

function readJobs() {
  return new Promise((resolve, reject) => {
    const jobs = [];
    fs.createReadStream(jobsPath)
      .pipe(csv())
      .on("data", (row) => jobs.push({
        title: row.title,
        description: row.description,
        requiredSkills: (row["required skills"] || "").split("|").filter(Boolean),
        category: row.category,
        location: row.location,
        type: row.type,
      }))
      .on("end", () => resolve(jobs))
      .on("error", reject);
  });
}

app.get("/api/health", async (_request, response) => {
  try {
    const ml = await axios.get(`${mlServiceUrl}/health`, { timeout: 3000 });
    response.json({ status: "ok", ml: ml.data });
  } catch (error) {
    response.status(503).json({ status: "degraded", error: "ML service unavailable" });
  }
});

app.get("/api/jobs", async (request, response) => {
  try {
    const jobs = await readJobs();
    const query = (request.query.search || "").toString().trim().toLowerCase();
    const category = (request.query.category || "").toString().trim().toUpperCase();
    const location = (request.query.location || "").toString().trim().toLowerCase();
    const filtered = jobs.filter((job) => {
      const matchesSearch = !query || `${job.title} ${job.description} ${job.requiredSkills.join(" ")}`
        .toLower().includes(query);
      const matchesCategory = !category || job.category === category;
      const matchesLocation = !location || job.location.toLower().includes(location);
      return matchesSearch && matchesCategory && matchesLocation;
    });
    response.json({ jobs: filtered, total: filtered.length });
  } catch (error) {
    console.error("Jobs loading failed:", error);
    response.status(500).json({ error: "Failed to load jobs" });
  }
});

app.post("/api/analyze", upload.single("file"), async (request, response) => {
  if (!request.file) {
    return response.status(400).json({ error: "PDF file is required" });
  }
  try {
    const form = new FormData();
    form.append("file", new Blob([request.file.buffer], { type: "application/pdf" }), request.file.originalname);
    const result = await axios.post(`${mlServiceUrl}/analyze`, form, { timeout: 60000 });
    response.json(result.data);
  } catch (error) {
    const status = error.response?.status || 502;
    response.status(status).json(error.response?.data || { error: "ML analysis failed" });
  }
});

app.post("/api/match", async (request, response) => {
  const { resumeText, jobText, category, jobCategory } = request.body;
  if (!resumeText || !jobText) {
    return response.status(400).json({ error: "resumeText and jobText are required" });
  }
  try {
    const result = await axios.post(`${mlServiceUrl}/match`, {
      resumeText,
      jobText,
      category: category || "",
      jobCategory: jobCategory || "",
    }, { timeout: 60000 });
    response.json(result.data);
  } catch (error) {
    const status = error.response?.status || 502;
    response.status(status).json(error.response?.data || { error: "ML matching failed" });
  }
});

const port = Number(process.env.PORT || 5000);
app.listen(port, () => console.log(`Resume Matcher API running on http://127.0.0.1:${port}`));
