# Deployment Guide

## 🚀 Deploying to Streamlit Cloud (Recommended)

Streamlit Cloud is the easiest way to deploy this dashboard.

### Steps:

1. **Push to GitHub:**
   ```bash
   cd "e:\FGA Data\Project_1"
   git init
   git add .
   git commit -m "Initial commit: Africa Disease Tracker"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/africa-disease-tracker.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your GitHub repository
   - Main file path: `app.py`
   - Click "Deploy"

3. **Done!** Your app will be live at `https://your-app-name.streamlit.app`

---

## 🌐 Alternative: Deploy to Vercel (Not Recommended for Streamlit)

**Note:** Vercel is optimized for Next.js/React apps. For Streamlit, use Streamlit Cloud instead.

If you still want to try Vercel:

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Create vercel.json:**
   Already created in project root

3. **Deploy:**
   ```bash
   vercel
   ```

**Warning:** Vercel may have issues with Streamlit's WebSocket connections. Streamlit Cloud is the recommended platform.

---

## 🐳 Docker Deployment

### Dockerfile (create this if needed):

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run:

```bash
docker build -t africa-disease-tracker .
docker run -p 8501:8501 africa-disease-tracker
```

---

## ☁️ Deploy to AWS/GCP/Azure

### AWS EC2:

1. Launch Ubuntu EC2 instance
2. SSH into instance
3. Install dependencies:
   ```bash
   sudo apt update
   sudo apt install python3-pip git
   git clone https://github.com/YOUR_USERNAME/africa-disease-tracker.git
   cd africa-disease-tracker
   pip3 install -r requirements.txt
   ```

4. Run with nohup:
   ```bash
   nohup streamlit run app.py --server.port=8501 --server.address=0.0.0.0 &
   ```

5. Configure security group to allow port 8501

### GCP Cloud Run / Azure Container Instances:
- Build Docker image
- Push to container registry
- Deploy to managed service

---

## 🔧 Environment Variables

No secrets required! All APIs used are public.

Optional (if you add authenticated APIs later):
- `WHO_API_KEY` - WHO API key (if needed)
- `IHME_TOKEN` - IHME GBD access token
- `CDC_APP_TOKEN` - CDC data app token

---

## 📊 Performance Optimization

For production deployment:

1. **Enable caching:**
   - Already implemented with `@st.cache_data` and `@st.cache_resource`

2. **Optimize data loading:**
   - Pre-generate datasets for faster load times
   - Use database instead of API calls for historical data

3. **CDN for static assets:**
   - Host images/charts on CDN if needed

---

## 🔒 Security Considerations

- No sensitive data in repository
- WHO API requires no authentication
- All user inputs are sanitized
- XSRF protection enabled in config

---

## 📈 Monitoring

### Streamlit Cloud:
- Built-in analytics dashboard
- View usage metrics
- Monitor errors

### Custom Monitoring:
- Add Google Analytics
- Integrate Application Insights
- Set up error tracking (Sentry)

---

## 🆘 Troubleshooting

### Common Issues:

**1. Module not found errors:**
```bash
pip install -r requirements.txt --upgrade
```

**2. Port already in use:**
```bash
streamlit run app.py --server.port=8502
```

**3. Memory issues with large datasets:**
- Reduce year range in config.py
- Implement pagination
- Use data sampling

---

## 🎯 Recommended Platform

**For this Streamlit app: Use Streamlit Cloud**

✅ Free for public repos  
✅ Automatic HTTPS  
✅ Built-in analytics  
✅ Zero configuration  
✅ GitHub integration  
✅ Auto-redeploy on push  

---

**Need help? Check the README.md or open an issue on GitHub**
