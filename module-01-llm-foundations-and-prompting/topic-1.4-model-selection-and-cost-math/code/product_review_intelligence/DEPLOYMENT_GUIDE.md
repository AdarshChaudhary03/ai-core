# 🚀 HuggingFace Spaces Deployment Guide

This is the easiest way to deploy your Gradio app and share it with the world.

## Step-by-Step Deployment

### 1. Create a HuggingFace Account
- Go to [huggingface.co](https://huggingface.co)
- Sign up (free)
- Verify your email

### 2. Create a New Space
- Click your profile → **New Space**
- Name: `product-review-intelligence`
- Space SDK: Select **Gradio**
- Visibility: **Public** (or Private if you prefer)
- Click "Create Space"

### 3. Upload Files

You'll see an empty Space with a file browser. Upload:
- `app.py` (main application)
- `reviews_dataset.csv` (sample data)
- `requirements.txt` (dependencies)
- `README.md` (documentation)

**Option A**: Drag and drop files in the web interface
**Option B**: Use git (for automatic deploys)

```bash
# Clone your Space repo
git clone https://huggingface.co/spaces/YOUR_USERNAME/product-review-intelligence
cd product-review-intelligence

# Copy files
cp /path/to/app.py .
cp /path/to/reviews_dataset.csv .
cp /path/to/requirements.txt .
cp /path/to/README.md .

# Push to HuggingFace
git add .
git commit -m "Initial commit: Product Review Intelligence"
git push
```

### 4. Wait for Build

The Space will automatically:
1. Install Python dependencies from `requirements.txt`
2. Run `app.py`
3. Launch Gradio interface

**Build time**: 2-5 minutes (first time loads models)

### 5. Share Your Space

Your Space URL:
```
https://huggingface.co/spaces/YOUR_USERNAME/product-review-intelligence
```

Share this link! Users can interact with your app without installing anything.

---

## Advanced Deployment Options

### Option A: Add Custom Environment Variables

If you add API keys or secrets:

1. Go to Space Settings → Secrets and Variables
2. Add your secret (e.g., HuggingFace API token)
3. Reference in code:

```python
import os
HF_TOKEN = os.getenv("HF_TOKEN")
```

### Option B: Custom Hardware

For faster inference, upgrade hardware:

1. Space Settings → Hardware
2. Choose GPU (T4, A100, etc.) - costs apply
3. Auto-allocates when Space gets traffic

### Option C: Persistent Storage

Add `data/` directory for file uploads:

```python
# In app.py
UPLOAD_DIR = "/data/"  # Persists between reloads
```

---

## Monitoring Your Space

### View Logs
- Click "Logs" tab to see what's happening
- Debug errors from model loading

### Check Performance
- View Space Analytics (if enabled)
- See how many people visited

### Update Your App
Just push new code via git:

```bash
# Make changes to app.py
git add app.py
git commit -m "Add new feature"
git push
```

Space auto-rebuilds and redeploys!

---

## Troubleshooting

### Model Download Fails
- Issue: First run times out downloading models
- Fix: Space will auto-retry, or increase timeout in app

### Out of Memory
- Issue: OOM with large models
- Fix: Use smaller models or upgrade to GPU

### Dataset Not Found
- Issue: `FileNotFoundError: reviews_dataset.csv`
- Fix: Make sure CSV is in same directory as `app.py`

---

## Cost Considerations

| Feature | Cost |
|---------|------|
| Basic Space (CPU) | Free ✅ |
| GPU T4 (4GB) | ~$0.50/day |
| GPU A100 (40GB) | ~$4.00/day |
| Data Storage | Free (up to size) |

**Recommendation**: Start with free CPU tier, upgrade if needed.

---

## Privacy & Security

✅ **Public Spaces**: Anyone can use your app
✅ **Private Spaces**: Only you can access
✅ **Data**: Not stored unless you explicitly save
✅ **Models**: Downloaded from HuggingFace (safe)

---

## Example Space

My example deployment:
```
https://huggingface.co/spaces/your-username/product-review-intelligence
```

---

## Quick Commands Reference

```bash
# View Space git log
git log --oneline

# View current files
ls -la

# Check file size
du -sh requirements.txt

# Test locally before pushing
python app.py
```

---

## Get Help

- [HuggingFace Spaces Docs](https://huggingface.co/docs/hub/spaces)
- [Gradio Docs](https://gradio.app/)
- [HuggingFace Community Forum](https://discuss.huggingface.co/)

---

**Happy Deploying! 🎉**
