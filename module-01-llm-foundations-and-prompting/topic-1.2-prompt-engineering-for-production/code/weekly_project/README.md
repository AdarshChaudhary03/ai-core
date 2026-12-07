# Prompt Optimizer - Minimal CLI Tool

**One-file app to test prompts across OpenAI, Claude, and Gemini simultaneously.**

Perfect for learning prompt engineering!

## ⚡ Quick Start (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get API Keys (Free!)

| Service | Sign Up | Get Key |
|---------|---------|---------|
| **OpenAI** | https://platform.openai.com/signup | https://platform.openai.com/api-keys |
| **Anthropic Claude** | https://console.anthropic.com/ | API Keys section |
| **Google Gemini** | https://makersuite.google.com/ | Create API Key |

All offer free credits to start!

### 3. Configure API Keys
```bash
# Copy example to .env
cp .env.example .env

# Edit .env and paste your keys
nano .env
```

Your `.env` should look like:
```
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
GOOGLE_API_KEY=your-google-key-here
```

### 4. Run the App
```bash
python app.py
```

## 🎯 How It Works

```
You enter a prompt
    ↓
Tests with 3 LLMs simultaneously
    ├─ OpenAI GPT-4 Turbo
    ├─ Claude 3 Opus
    └─ Gemini 2.0 Flash
    ↓
Scores each response (1-5) on:
    ├─ Accuracy
    ├─ Clarity
    ├─ Completeness
    └─ Usefulness
    ↓
Compares: Speed, Cost, Quality
    ↓
Suggests prompt improvements
    ↓
Saves JSON report
```

## 📊 Example Output

```
🎯 OpenAI GPT-4
   Overall Score: 4.6/5
   Accuracy: 5/5
   Clarity: 4/5
   Completeness: 4/5  
   Usefulness: 5/5
   Tokens: 234 | Latency: 1.23s | Cost: $0.0189

💡 IMPROVEMENT SUGGESTIONS:
   1. Be more specific about the audience
   2. Define the desired format (bullet points, paragraphs, etc.)
   3. Add constraints if needed (length, style, tone)
```

## 📁 Project Structure

```
day-5-weekly-project/
├── app.py              # Single file with everything
├── requirements.txt    # Python dependencies
├── .env.example        # Template (copy to .env)
├── .gitignore          # Ignore API keys in git
└── reports/            # Generated JSON reports
```

## 🚀 What You Can Learn

1. **Prompt Engineering**: See how different prompts get different quality scores
2. **LLM Comparison**: Which model is best for different tasks?
3. **Cost vs Quality**: Trade-offs between speed, quality, and cost
4. **API Integration**: How to use multiple APIs in one app
5. **Python**: See real code patterns for AI apps

## 💡 Try These Prompts

### Test 1: Simple Explanation
```
What is blockchain?
```
See which LLM explains it most clearly.

### Test 2: Creative Task
```
Write a haiku about artificial intelligence
```
See which LLM is most creative.

### Test 3: Better Prompt
```
Explain machine learning in 3 sentences for a high school student.
Use everyday examples. Avoid technical jargon.
```
Notice how more specific prompts get better scores!

### Test 4: Code Generation
```
Write a Python function that checks if a number is prime. 
Include comments explaining the logic.
```
Compare coding ability across models.

## 💰 Cost Estimate

| Task | Cost |
|------|------|
| Single prompt test | $0.05-0.15 |
| 10 prompts test | $0.50-1.50 |

Most services offer **$5-20 free credits** to start!

## 🔧 Customization

Edit `app.py` to:

**Change models:**
```python
# Line 47: Change the model names
model="gpt-4-turbo"  # Change to gpt-3.5-turbo for faster/cheaper
model="claude-3-opus-20250219"  # Change to claude-3-sonnet for faster
```

**Change temperature (creativity):**
```python
temperature=0.7  # 0 = deterministic, 1 = creative
```

**Change max tokens:**
```python
max_tokens=500  # How long responses can be
```

## ⚠️ Troubleshooting

### "API key not found"
→ Make sure `.env` file exists with your actual keys (not placeholder text)

### "Connection timeout"
→ Check internet. Try simpler prompt. Wait and retry.

### "ModuleNotFoundError"
→ Run: `pip install -r requirements.txt`

### "JSON parsing error"
→ Sometimes happens. Just try again.

## 📚 Learn More

- **Prompt Engineering Guide**: https://www.promptingguide.ai
- **OpenAI Docs**: https://platform.openai.com/docs
- **Claude Docs**: https://docs.anthropic.com
- **Google Gemini Docs**: https://ai.google.dev/docs

## 🎓 Educational Value

This minimal app teaches you:
- ✅ How different LLMs work
- ✅ How to evaluate AI responses
- ✅ What makes a good prompt
- ✅ How to use multiple APIs
- ✅ Python programming patterns

Perfect starting point for AI/prompt engineering learning!

---

**Made for students learning about LLMs & prompt engineering** 🚀
