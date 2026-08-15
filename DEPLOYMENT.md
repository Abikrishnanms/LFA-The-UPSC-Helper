# 🚀 Simple 1-Click Deployment Guide for LFA — The UPSC Helper

This repository is **100% configured for 1-click deployment on Vercel**.

---

## 🌟 Method 1: Deploy on Vercel (Easiest & Fastest - Recommended)

### Option A: Via Vercel Web Dashboard (1-Click)
1. Push your repository to your GitHub account (`git push origin main`).
2. Log into **[Vercel.com](https://vercel.com)**.
3. Click **Add New...** → **Project**.
4. Select your **`LFA-The-UPSC-Helper`** repository and click **Deploy**.
5. *Done!* Vercel will automatically detect `vercel.json`, build the static frontend from `public/`, and deploy the serverless Python AI engine from `api/index.py`.

### Option B: Via Vercel CLI (From your computer terminal)
```bash
# 1. Install Vercel CLI
npm i -g vercel

# 2. Deploy instantly
vercel --prod
```

---

## 🚀 Method 2: Deploy on Render / Netlify / Railway

Because the repository includes `Procfile` and `render.yaml`:
1. Push code to GitHub.
2. Sign in to **[Render.com](https://render.com)** → **New Web Service**.
3. Select your repository → Click **Deploy**.

---

## 🐳 Method 3: Deploy via Docker

```bash
docker build -t lfa-upsc-helper .
docker run -d -p 8000:8000 --name lfa-app lfa-upsc-helper
```

Access at `http://localhost:8000`.

---

## 🔍 Live Production Health Verification
Once deployed on Vercel or Render, your API health check is live at:
`GET https://your-app-name.vercel.app/api/health`
