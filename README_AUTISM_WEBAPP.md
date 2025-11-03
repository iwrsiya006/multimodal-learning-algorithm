# 🌟 Autism Learning WebApp

A web-based version of the AutismApp that preserves ALL original logic while providing a kid-friendly, ASD Level 1 appropriate interface.

## ✨ Features

- **🎥 Real-time Emotion Tracking**: Uses your camera to monitor emotions during learning
- **📊 Intelligent Mode Switching**: Automatically switches between Visual, Auditory, and Kinesthetic modes based on frustration levels
- **👁️ Visual Learning**: Pictures, emojis, and visual counting exercises
- **Auditory Learning**: Audio questions with text-to-speech support
- **🖱️ Kinesthetic Learning**: Interactive drag-and-drop tasks
- **📝 Complete Data Logging**: All learner interactions saved to CSV files
- **🎨 ASD-Friendly Design**: Calm colors, clear fonts, and simple navigation designed for children with autism

## 🚀 Quick Start

1. **Install Requirements**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the WebApp**:
   ```bash
   python run_autism_webapp.py
   ```

3. **Open Your Browser**:
   - The browser should open automatically to `http://localhost:5002`
   - If not, manually navigate to that address

## 📁 Key Files

### WebApp Core
- `autism_webapp.py` - Main Flask application (converted from AutismApp.py)
- `emotion_tracker_webapp.py` - Camera-based emotion tracking (from Emoitiontracker.py)
- `frustration_webapp.py` - Frustration analysis (from Frustraiton.py)
- `run_autism_webapp.py` - Simple launcher script

### Templates (Kid-Friendly UI)
- `templates/autism_index.html` - Learner ID input page with fun animations
- `templates/autism_learning.html` - Main learning interface with camera view

### Original Files (Preserved)
- `AutismApp.py` - Original tkinter application (unchanged)
- `Emoitiontracker.py` - Original emotion tracker (unchanged)
- `Frustraiton.py` - Original frustration analysis (unchanged)

## 🧠 How It Works (Original Logic Preserved)

### 1. **Learner Identification**
- Student enters their Learner ID
- System checks for previous frustration scores
- Determines starting learning mode

### 2. **Mode Selection Logic** (Unchanged from Original)
```python
if frustration_score is None:
    current_mode = "visual"  # New learner starts with visual
elif frustration_score >= 0.4:
    current_mode = get_next_mode(last_used_mode)  # High frustration = switch mode
else:
    current_mode = preferred_mode or last_used_mode or "visual"  # Low frustration = continue
```

### 3. **Learning Modes**

**Visual Mode** 👁️
- Shows pictures and emojis for counting
- Visual elements appear with animations
- Example: "Count the stars: ⭐⭐⭐"

**Auditory Mode**
- Plays audio files or uses text-to-speech
- Students listen and then type answers
- Example: Audio says "2 plus 3 equals what?"

**Kinesthetic Mode** 🖱️
- Interactive drag-and-drop tasks
- Students manipulate objects on screen
- Example: "Drag 2 circles to the box"

### 4. **Emotion Tracking** 🎥
- Camera continuously monitors facial expressions
- Uses DeepFace + MediaPipe for emotion recognition
- Fallback to mock emotions if libraries unavailable
- Emotions recorded: happy, sad, angry, neutral, focused, etc.

### 5. **Data Storage** 📊
- `learner_log{ID}.csv` - All responses, times, emotions
- `frustration_report{ID}.csv` - Per-test frustration scores
- `preferred_modes.csv` - Learner mode preferences

### 6. **Frustration Analysis** 📈
- Calculates frustration based on:
  - Error rate (incorrect/skipped answers)
  - Response time pressure
  - Negative emotion prevalence
- Score 0.0-1.0 where >0.4 triggers mode switch

## 🎨 Design for ASD Level 1

### Visual Design
- **Calm Colors**: Soft blues, greens, and warm tones
- **Large Fonts**: Comic Sans MS for readability
- **Clear Navigation**: Simple buttons with emojis
- **Consistent Layout**: Predictable interface structure

### Interaction Design
- **Immediate Feedback**: Visual/audio confirmation for actions
- **No Time Pressure**: Students can take their time
- **Error Tolerance**: Skip options available
- **Celebration**: Fun animations for completed tasks

### Accessibility
- **High Contrast**: Clear text on backgrounds
- **Focus Indicators**: Keyboard navigation support
- **Screen Reader**: Semantic HTML structure
- **Responsive**: Works on tablets and computers

## 🔧 Technical Details

### Camera Requirements
- Webcam/built-in camera required for emotion tracking
- Browsers will request camera permission
- Works in Chrome, Firefox, Safari, Edge

### Browser Compatibility
- ✅ Chrome 60+
- ✅ Firefox 55+
- ✅ Safari 11+
- ✅ Edge 79+

### Dependencies
- **Flask 2.3.3** - Web framework
- **OpenCV** - Camera handling
- **DeepFace** - Emotion recognition
- **MediaPipe** - Face detection
- **Pandas** - Data processing

## 🛠️ Troubleshooting

### Camera Issues
1. Check browser permissions for camera access
2. Ensure no other apps are using the camera
3. Try refreshing the page
4. Check if camera works in other applications

### Installation Issues
1. Update pip: `pip install --upgrade pip`
2. Install requirements one by one if batch install fails
3. Use virtual environment: `python -m venv autism_env`

### Performance Issues
1. Close other browser tabs
2. Ensure good lighting for camera
3. Use Chrome for best performance

## 📊 Data Privacy

- **Local Only**: All data stays on your computer
- **No Internet**: Emotion data never leaves your device
- **Secure**: Only you and teachers can access the files
- **Transparent**: You can view all CSV files

## 🎓 Educational Benefits

### For Students
- **Personalized Learning**: Adapts to individual needs
- **Reduced Frustration**: Switches modes when struggling
- **Engaging Interface**: Fun, colorful, and interactive
- **Self-Paced**: No time pressure or stress

### For Teachers
- **Detailed Analytics**: Emotion and performance data
- **Progress Tracking**: See learning patterns over time
- **Mode Preferences**: Understand each student's optimal learning style
- **Intervention Signals**: Frustration alerts for timely support

## 🤝 Support

For technical support or questions about the autism learning webapp, please:
1. Check this README for common solutions
2. Review the original AutismApp.py for logic reference
3. Check browser console for JavaScript errors
4. Verify camera and microphone permissions

---

*This webapp maintains 100% compatibility with the original AutismApp.py logic while providing a modern, accessible web interface designed specifically for children with ASD Level 1.*

