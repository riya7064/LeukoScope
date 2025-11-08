# 🔬 Blood Cell Cancer Detection - Git Setup Guide

## 📦 Files to Include in Git

### ✅ Files to INCLUDE (commit to Git):
```
blood_cancer_ui.py              # Main application
blood-cell-cancer-detection.ipynb  # Training notebook
requirements.txt                # Dependencies
README.md                       # Full documentation
.gitignore                      # Git ignore rules
```

### ❌ Files to EXCLUDE (not commit):
```
.venv/                          # Virtual environment
__pycache__/                    # Python cache
*.keras files                   # Model files (too large - 100MB+)
*.zip files                     # Dataset archives
train/, val/, test/             # Dataset folders (too large)
```

---

## 🚀 Git Setup Steps

### 1. Initialize Git Repository
```bash
cd C:\Users\riyar\Desktop\Josline
git init
```

### 2. Add Files to Git
```bash
# Add specific files
git add blood_cancer_ui.py
git add blood-cell-cancer-detection.ipynb
git add requirements.txt
git add README.md
git add .gitignore

# Or add all (gitignore will exclude unwanted files)
git add .
```

### 3. Check What Will Be Committed
```bash
git status
```

### 4. Make Initial Commit
```bash
git commit -m "Initial commit: Blood Cell Cancer Detection System"
```

### 5. Create GitHub Repository

#### Option A: Via GitHub Website
1. Go to https://github.com/new
2. Name: `blood-cell-cancer-detection`
3. Description: "AI-powered blood cell cancer detection using EfficientNetB3"
4. Keep it Public or Private
5. **DO NOT** initialize with README (we already have one)
6. Click "Create repository"

#### Option B: Via GitHub CLI (if installed)
```bash
gh repo create blood-cell-cancer-detection --public --source=. --remote=origin
```

### 6. Connect to GitHub
```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/blood-cell-cancer-detection.git

# Verify remote
git remote -v
```

### 7. Push to GitHub
```bash
# Push to main branch
git branch -M main
git push -u origin main
```

---

## 📝 Model File Management

Since `.keras` model files are too large for GitHub (100MB+ limit):

### Option 1: Git LFS (Git Large File Storage)
```bash
# Install Git LFS first
git lfs install

# Track .keras files
git lfs track "*.keras"
git add .gitattributes
git add best_model\(pre\).keras
git commit -m "Add model file with Git LFS"
git push
```

### Option 2: External Storage (Recommended)
Upload model to:
- **Google Drive**: Share with "Anyone with the link"
- **Kaggle Datasets**: Public dataset
- **Hugging Face Hub**: Model repository
- **GitHub Releases**: Attach as release asset

Then update README with download link.

---

## 🔄 Regular Git Workflow

### After Making Changes:
```bash
# Check what changed
git status

# Add changes
git add .

# Commit with message
git commit -m "Description of changes"

# Push to GitHub
git push
```

---

## 📁 Recommended File Structure for Git

```
blood-cell-cancer-detection/
├── blood_cancer_ui.py          ✅ Include
├── blood-cell-cancer-detection.ipynb  ✅ Include
├── requirements.txt            ✅ Include
├── README.md                   ✅ Include
├── .gitignore                  ✅ Include
├── LICENSE                     ✅ Include (optional)
├── .venv/                      ❌ Exclude (in .gitignore)
├── __pycache__/                ❌ Exclude (in .gitignore)
├── *.keras                     ❌ Exclude (too large)
├── *.zip                       ❌ Exclude (too large)
└── train/, val/, test/         ❌ Exclude (too large)
```

---

## 🌟 GitHub Repository Setup Checklist

- [ ] Initialize Git repository
- [ ] Add .gitignore file
- [ ] Commit essential files only
- [ ] Create GitHub repository
- [ ] Connect local to remote
- [ ] Push to GitHub
- [ ] Add repository description
- [ ] Add topics/tags (machine-learning, deep-learning, medical-imaging, tensorflow)
- [ ] Upload model to external storage
- [ ] Update README with model download link
- [ ] Add GitHub repository link to project

---

## 💡 Additional Tips

### Add Topics to GitHub Repo:
```
machine-learning
deep-learning
tensorflow
keras
gradio
medical-imaging
cancer-detection
computer-vision
efficientnet
```

### Create a License:
```bash
# Add MIT License
# Go to GitHub repo → Add file → Create new file → LICENSE
# Use GitHub's license template
```

### Add Screenshots:
```
# Create a screenshots/ folder
# Add UI screenshots
# Reference in README
```

---

## 🔗 Useful Git Commands

```bash
# View commit history
git log --oneline

# Create new branch
git checkout -b feature-name

# Switch branches
git checkout main

# Pull latest changes
git pull

# Clone repository
git clone https://github.com/YOUR_USERNAME/blood-cell-cancer-detection.git

# Remove file from Git (keep local)
git rm --cached filename

# Undo last commit (keep changes)
git reset --soft HEAD~1
```

---

## ✅ Final Verification

Before pushing:
```bash
# Check file sizes
git ls-files --stage

# View what's being tracked
git ls-tree -r main --name-only

# Check gitignore is working
git status --ignored
```

---

**Ready to share your project with the world! 🚀**
