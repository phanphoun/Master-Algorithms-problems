# Algorithms Course - Complete Video Series

## 📚 Course Overview
Master Algorithms - Complete Programming Course with 12 episodes covering essential computer science topics.

## 🎯 Course Structure
- **6 Main Modules** covering fundamental to advanced algorithms
- **12 Episodes** (15-25 minutes each)
- **6+ Hours** of comprehensive content
- **Beginner to Advanced** progression

## 📁 Files Generated

### Thumbnails
- `algorithms_course_overview.png` - Main course thumbnail
- `thumbnail_generator.py` - Individual episode thumbnail generator
- Sample episode thumbnails for common topics

### Course Content
- `chatgpt_course_prompt.txt` - Complete prompt to generate course content

## 🚀 Quick Start

### 1. Generate Course Content
Copy the prompt from `chatgpt_course_prompt.txt` and paste it into ChatGPT to get your complete 12-episode course content.

### 2. Create Individual Episode Thumbnails
```python
from thumbnail_generator import FacebookThumbnailGenerator

generator = FacebookThumbnailGenerator()
generator.create_thumbnail(
    title="Your Episode Title",
    subtitle="Episode Description",
    episode_number="01",
    output_filename="episode_01_thumbnail.png"
)
```

### 3. Generate All Thumbnails at Once
```bash
python thumbnail_generator.py
```

## 📋 Course Modules
1. **Data Structures** (Episodes 1-2)
2. **Search Algorithms** (Episodes 3-4)
3. **Sorting Algorithms** (Episodes 5-6)
4. **Dynamic Programming** (Episodes 7-8)
5. **Graph Algorithms** (Episodes 9-10)
6. **Optimization Techniques** (Episodes 11-12)

## 🎨 Thumbnail Features
- Facebook-optimized dimensions (1200x628px)
- Professional design with consistent branding
- Customizable text and styling
- Episode numbering support
- Automatic text wrapping

## 📱 Social Media Ready
All thumbnails are optimized for Facebook and other social media platforms. Use the main overview thumbnail for course promotion and individual thumbnails for each episode.

## 🔧 Requirements
- Python 3.x
- Pillow library (install with `pip install -r requirements.txt`)

## 💡 Tips
- Use consistent branding across all episodes
- Update colors and fonts to match your brand
- Add your logo to the thumbnails if needed
- Consider creating different thumbnail variants for A/B testing

Good luck with your algorithms course! 🚀
