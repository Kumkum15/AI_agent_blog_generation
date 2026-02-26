# AI_agent_blog_generation
AI-powered SEO Blog Generator built with FastAPI and OpenAI. Generates structured, keyword-optimized blogs with proper H1–H3 hierarchy, primary &amp; secondary keyword planning, and intelligent revision workflows for high-ranking, human-like content.

# AI SEO Blog Generator

An AI-powered SEO blog generation system built with FastAPI and OpenAI.

This application generates fully structured, SEO-optimized blog posts using:

- Intelligent keyword planning (short, high-intent primary keywords)
- Proper heading hierarchy (#, ##, ###)
- Clean markdown formatting for CMS copy-paste
- Professional tone enforcement
- Structured revision system (Claude-style rewriting)

---

## Features

- AI Keyword Planner  
  - Generates short 2–4 word primary keywords  
  - Creates relevant secondary keyword variations  
  - Avoids long title-based keywords  

- Structured Blog Generation  
  - Proper Markdown hierarchy (#, ##, ###)  
  - Meta Title + Meta Description included  
  - SEO-optimized content  
  - Clean formatting for WordPress / CMS  

- Blog Revision Engine  
  - Users cannot manually edit blog text  
  - Changes are provided separately as feedback  
  - Full blog rewritten incorporating requested improvements  

- Safety & Professional Controls  
  - No abusive language  
  - No vulgar content  
  - No hate speech  
  - No political propaganda  
  - Brand-safe tone  

---

## Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/ai-seo-blog-generator.git
cd ai-seo-blog-generator
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

Activate:

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Add environment variables

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

Then open:

```
http://127.0.0.1:8000
```

---

## How It Works

1. User enters topic  
2. Keyword planner generates optimized keywords  
3. Prompt builder constructs structured SEO prompt  
4. OpenAI generates formatted blog  
5. If revision requested → Full blog rewritten  

---

## Future Improvements

- Keyword density validator  
- Blog version history  
- Database integration  
- CMS auto-publishing  
- Analytics integration  

---

## 👩‍💻 Author

Kumkum Hirani  

AI & Data Enthusiast building production-grade AI systems.
