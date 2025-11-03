# 🎓 Autism Learning App - Complete System

A comprehensive learning application designed for individuals with autism, featuring emotion tracking, adaptive learning modes, and progressive skill development.

## 🚀 Quick Start

### Option 1: Simple GUI Launcher (Recommended)
```bash
python simple_launcher.py
```
This opens a user-friendly interface that checks your system and starts the complete learning session with one click.

### Option 2: Command Line Launcher
```bash
python main_app_launcher.py
```
This runs the complete learning session automatically from the command line.

## 📋 System Requirements

- **Python**: 3.7 or higher
- **Camera**: Required for emotion tracking
- **Dependencies**: All listed in `requirements.txt`

## 🔧 Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Verify installation:**
   ```bash
   python simple_launcher.py
   ```
   The launcher will check all requirements and show system status.

## 🎯 Learning Session Flow

The app automatically runs through this complete learning sequence:

### 1. 🧠 Autism WebApp (`run_autism_webapp.py`)
- **Port**: 5000
- **Features**:
  - Visual, Auditory, and Kinesthetic learning modes
  - Real-time emotion tracking
  - Interactive drag-and-drop tasks
  - Adaptive difficulty based on performance
  - Professional, emoji-free interface

### 2. 🔍 Preferred Mode Analysis (`preferred_mode_analyzer.py`)
- Analyzes learning patterns from the autism webapp
- Determines the most effective learning mode for the user
- Saves results to `preferred_modes.csv`

### 3. ➕ Addition Practice (`run_addition_app.py`)
- **Port**: 5001
- **Features**:
  - Runs in the user's preferred learning mode
  - Emotion tracking during practice
  - Progressive difficulty
  - Comprehensive logging and analysis

### 4. ➖ Subtraction Practice (`run_subtraction_app.py`)
- **Port**: 5003
- **Features**:
  - Runs in the user's preferred learning mode
  - Interactive subtraction with drag-and-drop
  - Real-time feedback and emotion tracking
  - Performance analytics

## 🎮 Manual Usage (Individual Components)

If you want to run components individually:

### Autism WebApp Only
```bash
python run_autism_webapp.py
```
Then open: http://localhost:5000

### Addition Practice Only
```bash
python run_addition_app.py
```
Then open: http://localhost:5001

### Subtraction Practice Only
```bash
python run_subtraction_app.py
```
Then open: http://localhost:5003

## 📊 Data and Analytics

The app generates several data files for analysis:

- `preferred_modes.csv` - Learning mode preferences
- `learner_log1.csv` - Session data from autism webapp
- `addition_practice_log1.csv` - Addition practice data
- `subtraction_practice_log1.csv` - Subtraction practice data
- `frustration_report1.csv` - Emotion and frustration analysis

## 🎨 Features

### Professional Interface
- Clean, emoji-free design
- Professional typography (Inter font family)
- Consistent color schemes
- Accessible UI elements

### Adaptive Learning
- Automatic mode switching based on performance
- Emotion-based difficulty adjustment
- Personalized learning paths
- Progress tracking

### Interactive Elements
- Drag-and-drop kinesthetic tasks
- Visual learning with emojis and graphics
- Auditory learning with text-to-speech
- Real-time feedback and validation

### Emotion Tracking
- Camera-based emotion detection
- Frustration analysis
- Performance correlation with emotions
- Privacy-focused (all data stays local)

## 🔧 Troubleshooting

### Common Issues

1. **Camera not working:**
   - Check camera permissions
   - Ensure no other app is using the camera
   - Try restarting the application

2. **Port conflicts:**
   - Close other applications using ports 5000, 5001, or 5003
   - Restart the application

3. **Missing dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Python version issues:**
   - Ensure Python 3.7+ is installed
   - Check with: `python --version`

### Error Messages

- **"Camera not accessible"**: Check camera permissions and availability
- **"Missing dependencies"**: Run `pip install -r requirements.txt`
- **"Port already in use"**: Close other applications or restart

## 📁 File Structure

```
Autism App/
├── simple_launcher.py          # GUI launcher (start here)
├── main_app_launcher.py        # Command line launcher
├── run_autism_webapp.py        # Main autism learning app
├── run_addition_app.py         # Addition practice app
├── run_subtraction_app.py      # Subtraction practice app
├── preferred_mode_analyzer.py  # Learning mode analysis
├── requirements.txt            # Python dependencies
├── templates/                  # HTML templates
├── questions.csv              # Question database
├── preferred_modes.csv        # Learning preferences
└── README_COMPLETE_APP.md     # This file
```

## 🎯 Learning Modes

### Visual Mode
- Picture-based questions
- Emoji representations
- Color-coded feedback
- Visual progress indicators

### Auditory Mode
- Text-to-speech questions
- Audio feedback
- Spoken instructions
- Sound-based validation

### Kinesthetic Mode
- Drag-and-drop interactions
- Physical manipulation
- Touch-based learning
- Interactive tasks

## 🔒 Privacy and Security

- **Local Processing**: All emotion tracking happens on your computer
- **No Data Transmission**: No information is sent to external servers
- **User Control**: All data files are stored locally and can be deleted
- **Camera Privacy**: Camera is only used for emotion tracking during active sessions

## 🚀 Advanced Usage

### Custom Question Sets
Edit `questions.csv` to add custom questions:
```csv
question,mode,answer,kinesthetic_file
"What is 2 + 3?",visual,5,
"Count the apples",auditory,3,
"Drag 4 stars",kinesthetic,4,kinesthetic_task_1.html
```

### Custom Learning Modes
Modify the preferred mode analyzer to add new learning mode detection algorithms.

### Data Analysis
Use the generated CSV files for detailed learning analytics and progress tracking.

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify all requirements are installed
3. Check system compatibility
4. Review error messages in the console

## 🎉 Success Stories

The app has been designed to provide:
- **Engaging Learning**: Interactive, adaptive content
- **Progress Tracking**: Detailed analytics and feedback
- **Emotional Support**: Real-time emotion detection and response
- **Personalized Experience**: Mode-based learning optimization

---

**🎓 Happy Learning!** 

The Autism Learning App is designed to make learning engaging, accessible, and effective for everyone.





