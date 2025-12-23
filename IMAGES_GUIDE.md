# 📸 How to Add Your Profile Picture and Project Images

## ❗ Why Your Image Isn't Showing

The `static/images` folder was **empty**! That's why your profile picture wasn't displaying.

---

## 1️⃣ Add Your Profile Picture

### Step 1: Save Your Photo
1. Take the image you attached earlier
2. Save it as **`profile.jpg`**
3. Put it in: **`d:\Online_portfolio\static\images\profile.jpg`**

### Step 2: Update the Template

Once you save the image, uncomment this line in `templates/index.html`:

**Find this (around line 25):**
```html
<i class="fas fa-user"></i>
<!-- Replace with: <img src="{{ url_for('static', filename='images/profile.jpg') }}" alt="{{ data.name }}"> -->
```

**Replace with:**
```html
<img src="{{ url_for('static', filename='images/profile.jpg') }}" alt="{{ data.name }}">
```

**Do the same in `templates/about.html`:**
Replace the `<i class="fas fa-user"></i>` with:
```html
<img src="{{ url_for('static', filename='images/profile.jpg') }}" alt="{{ data.name }}">
```

---

## 2️⃣ Add Project Images

I've already created a `static/images/projects/` folder for you!

### Option A: Find Your Own Images (Recommended)

Save these 5 images to the projects folder:

1. **`videogame.jpg`** - Screenshot of your video game store
2. **`housekeeping.jpg`** - Screenshot of housekeeping service
3. **`mobile-app.jpg`** - Screenshot of your Flutter mobile app
4. **`ai-assistant.jpg`** - Screenshot of your AI assistant
5. **`portfolio.jpg`** - Screenshot of this portfolio

Save them to: **`d:\Online_portfolio\static\images\projects\`**

### Option B: Use Placeholder Images

You can use free placeholder images from:
- **Unsplash** - https://unsplash.com/ (search: gaming, cleaning, mobile app, AI, website)
- **Pexels** - https://www.pexels.com/
- **Pixabay** - https://pixabay.com/

### Download Suggestions:

**For Video Game Store:**
- Search: "gaming controller", "video game console", "esports"
- https://unsplash.com/s/photos/gaming

**For Housekeeping Service:**
- Search: "cleaning service", "housekeeping", "home cleaning"
- https://unsplash.com/s/photos/housekeeping

**For Mobile App:**
- Search: "mobile app", "smartphone app", "flutter"
- https://unsplash.com/s/photos/mobile-app

**For AI Assistant:**
- Search: "artificial intelligence", "AI robot", "technology"
- https://unsplash.com/s/photos/artificial-intelligence

**For Portfolio:**
- Search: "web development", "coding", "website design"
- https://unsplash.com/s/photos/web-development

---

## 3️⃣ Update Templates to Show Project Images

I've already added the `image` field to each project in `app.py`. Now update the templates:

### Update `templates/index.html`

**Find this (around line 95):**
```html
<div class="project-image">
    <div class="project-overlay">
```

**Replace entire project-image section with:**
```html
<div class="project-image" style="background-image: url('{{ url_for('static', filename=project.image) }}'); background-size: cover; background-position: center;">
    <div class="project-overlay">
```

### Update `templates/projects.html`

**Find this (around line 20):**
```html
<div class="project-image-full">
    <div class="project-placeholder">
        <i class="fas fa-laptop-code"></i>
    </div>
```

**Replace with:**
```html
<div class="project-image-full" style="background-image: url('{{ url_for('static', filename=project.image) }}'); background-size: cover; background-position: center;">
    <div class="project-placeholder" style="background: rgba(0,0,0,0.3);">
        <!-- Image as background -->
    </div>
```

---

## 4️⃣ Quick Screenshot Guide

### How to Take Screenshots of Your Projects:

**For Web Projects (Video Game Store, Housekeeping):**
1. Open the project in your browser
2. Press `Windows + Shift + S`
3. Select area to capture
4. Save and rename appropriately

**For Mobile App:**
1. Run your Flutter app
2. Take screenshot in emulator or phone
3. Crop to show main screen

**For AI Assistant:**
1. Run the application
2. Take screenshot of the interface
3. Crop to square or landscape

**For Portfolio:**
1. Open your portfolio in browser
2. Take full-page screenshot
3. Or just screenshot the hero section

---

## 5️⃣ Image Specifications

**Profile Picture:**
- Format: JPG or PNG
- Size: 500x500px (square)
- File size: Under 500KB
- Name: `profile.jpg`

**Project Images:**
- Format: JPG
- Size: 800x600px or 1200x800px (landscape)
- File size: Under 1MB each
- Names: As specified in `app.py`

---

## 6️⃣ Folder Structure

Your images should be organized like this:

```
static/
  images/
    profile.jpg                    ← Your profile picture
    projects/
      videogame.jpg               ← Video game store screenshot
      housekeeping.jpg            ← Housekeeping service screenshot
      mobile-app.jpg              ← Flutter app screenshot
      ai-assistant.jpg            ← AI assistant screenshot
      portfolio.jpg               ← Portfolio screenshot
```

---

## 🎨 Alternative: Use Icons Instead

If you don't want to add images right now, you can use themed icons:

### Update projects.html to use Font Awesome icons:

```html
<div class="project-image-full">
    <div class="project-placeholder">
        {% if 'Video Game' in project.title %}
            <i class="fas fa-gamepad"></i>
        {% elif 'Housekeeping' in project.title %}
            <i class="fas fa-broom"></i>
        {% elif 'Mobile App' in project.title %}
            <i class="fas fa-mobile-alt"></i>
        {% elif 'AI' in project.title %}
            <i class="fas fa-robot"></i>
        {% elif 'Portfolio' in project.title %}
            <i class="fas fa-laptop-code"></i>
        {% else %}
            <i class="fas fa-code"></i>
        {% endif %}
    </div>
```

---

## ✅ Checklist

- [ ] Save profile picture as `static/images/profile.jpg`
- [ ] Uncomment image tags in `index.html` and `about.html`
- [ ] Take/download screenshots for all 5 projects
- [ ] Save project images to `static/images/projects/`
- [ ] Rename them correctly (videogame.jpg, housekeeping.jpg, etc.)
- [ ] Update templates to display project images
- [ ] Refresh browser to see changes
- [ ] All images loading correctly

---

## 🐛 Troubleshooting

**Profile picture not showing?**
- Check file name is exactly `profile.jpg` (lowercase)
- Make sure it's in `static/images/` folder
- Check if you uncommented the img tag in templates
- Refresh browser (Ctrl + F5)

**Project images not showing?**
- Verify file names match exactly what's in `app.py`
- Check images are in `static/images/projects/` folder
- Make sure templates are updated to show images
- Clear browser cache

**Images too large/small?**
- Resize using Windows Photos app or online tool
- Recommended: 800x600px for projects
- Recommended: 500x500px for profile

---

## 💡 Pro Tip

Take professional screenshots:
1. Use full screen, no distractions
2. Show the best features of your project
3. Good lighting/contrast for mobile app screenshots
4. Consider using mockups for mobile apps (e.g., place screenshot in phone frame)

---

**Once you add the images, your portfolio will look amazing! 🎉**
