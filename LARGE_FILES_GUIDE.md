# Large Files Management Guide

## Current Setup

Your project contains large media files that shouldn't be pushed to GitHub via regular Git:

### Large Files in Your Project:
- `audios/` folder (20+ MP3 files)
- `videos/` folder (20+ MP4 files) 
- `jsons/` folder (generated from mp3_to_json.py)
- `embeddings.joblib` (processed embeddings)

## Solutions Implemented

### 1. Updated .gitignore
- Added `audios/` and `videos/` folders to ignore list
- Added `jsons/` folder (generated files from mp3_to_json.py)
- Added common media file extensions (mp3, mp4, wav, etc.)
- This prevents these files from being tracked by Git

### 2. Created .gitattributes
- Set up Git LFS (Large File Storage) for media files
- If you decide to track some media files, they'll use LFS
- Includes configuration for models, data files, and images

## Recommended Approach

### Option A: Don't Track Media Files (Recommended)
```bash
# Your media files are already ignored by .gitignore
# Just commit your source code and documentation
git add .
git commit -m "Initial commit: RAG AI Teaching Assistant"
```

### Option B: Use Git LFS for Essential Media Files
If you want to share some media files:

1. **Install Git LFS** (if not already installed):
   ```bash
   git lfs install
   ```

2. **Add specific files to LFS**:
   ```bash
   git lfs track "audios/sample_audio.mp3"
   git lfs track "videos/sample_video.mp4"
   ```

3. **Add and commit**:
   ```bash
   git add .gitattributes
   git add audios/sample_audio.mp3
   git commit -m "Add sample media files via LFS"
   ```

### Option C: Use External Storage
- Upload large files to cloud storage (Google Drive, Dropbox, AWS S3)
- Include download instructions in README
- Store only file metadata/hashes in Git

## What NOT to Do
❌ Don't push large files directly to Git (will fail or slow down repository)
❌ Don't commit binary files without LFS
❌ Don't ignore the .gitignore file

## What TO Do
✅ Keep source code, scripts, and documentation in Git
✅ Use Git LFS for essential large files only
✅ Document how to obtain large files in README
✅ Consider using data versioning tools (DVC) for ML projects

## Next Steps
1. Choose your approach (A, B, or C)
2. Run `git add .` and `git commit -m "Initial commit"`
3. Create a README with instructions for obtaining media files
4. Set up your GitHub repository

## GitHub Repository Setup
When creating your GitHub repo:
- Don't initialize with README (you already have files)
- Consider using a private repository if media contains copyrighted content
- Set up GitHub LFS if using Option B (has usage limits on free accounts)

