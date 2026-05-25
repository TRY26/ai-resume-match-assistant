# Live Deployment Guide

This guide explains how to deploy the **AI Resume Match Assistant** to the web for free.

## Deployment Architecture
* **Backend (FastAPI)**: Deployed on **Hugging Face Spaces** (Docker space) or **Render**.
* **Frontend (Streamlit)**: Deployed on **Streamlit Community Cloud** (connects to your GitHub).

---

## 1. Deploy the Backend (FastAPI)

We recommend using **Hugging Face Spaces** because it offers a free 16GB RAM container, which is perfect for loading the `sentence-transformers` model.

### Option A: Hugging Face Spaces (Recommended - Free)
1. Go to [Hugging Face](https://huggingface.co/) and create a free account.
2. Click on your profile picture in the top-right and select **New Space**.
3. Fill out the creation form:
   * **Space name**: `ai-resume-backend` (or similar)
   * **SDK**: **Docker** (select "Blank" template)
   * **Public/Private**: Select according to your preference.
4. Once the Space is created, go to the **Settings** tab.
5. Scroll down to **Variables and secrets** and click **New secret**:
   * **Name**: `GEMINI_API_KEY`
   * **Value**: *Your Google Gemini API key (from [Google AI Studio](https://aistudio.google.com/))*
6. Upload the contents of the `backend/` folder to the Space repository (you can use Git or the web UI):
   * [Dockerfile](file:///Users/varsha/Desktop/ai-resume-match-assistant/backend/Dockerfile)
   * [requirements.txt](file:///Users/varsha/Desktop/ai-resume-match-assistant/backend/requirements.txt)
   * [app/](file:///Users/varsha/Desktop/ai-resume-match-assistant/backend/app)
7. Hugging Face will automatically build the Docker image and deploy the FastAPI server.
8. Locate your backend URL by clicking the **Embed this Space** button (under the three dots menu top-right) and copying the **Direct URL** (e.g., `https://username-space-name.hf.space`).

### Option B: Render (Free Tier)
1. Go to [Render](https://render.com/) and connect your GitHub account.
2. Click **New +** > **Web Service**.
3. Connect your project repository.
4. Configure the service:
   * **Root Directory**: `backend`
   * **Runtime**: `Docker`
5. Go to the **Environment** tab and add:
   * Key: `GEMINI_API_KEY`, Value: *your_gemini_api_key*
6. Click **Deploy Web Service**. Once deployed, copy the service URL.

---

## 2. Deploy the Frontend (Streamlit)

1. Push your code repository (with both frontend and backend) to **GitHub**.
2. Go to [Streamlit Community Cloud](https://streamlit.io/cloud) and sign in with GitHub.
3. Click **New app** (or **Deploy an app**).
4. Fill in the form:
   * **Repository**: Select your project repo.
   * **Branch**: `main` (or active branch).
   * **Main file path**: `frontend/app.py`
5. Click **Advanced settings...** at the bottom.
6. In the **Secrets** text area, paste the following configuration (replace with your actual backend URL from Step 1):
   ```toml
   BACKEND_API_URL = "https://your-backend-service-url.com"
   ```
7. Click **Save**, then click **Deploy!**

Your live AI Resume Match Assistant will be up and running!
