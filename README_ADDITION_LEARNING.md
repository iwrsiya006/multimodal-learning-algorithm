# Addition Learning System - Autism App

## Overview

The Addition Learning System is a specialized module designed to teach one-digit addition to students with autism spectrum disorder (ASD) through their preferred learning style. The system automatically detects the student's preferred learning mode and provides personalized instruction.

## Features

### 🎯 **Adaptive Learning Mode Selection**
- Automatically determines the student's preferred learning style
- Shows only the preferred mode (no confusion from multiple options)
- Supports three learning modalities:
  - **Visual**: Picture-based learning with emojis and visual elements
  - **Kinesthetic**: Hands-on interactive tasks (drag & drop, tapping, grouping)
  - **Auditory**: Audio-based instruction and counting

### **5 Teaching Examples**
Each mode includes 5 comprehensive examples that demonstrate:
- Clear visual representation (for visual learners)
- Interactive tasks (for kinesthetic learners)  
- Audio instructions (for auditory learners)
- Teacher explanations
- Mathematical equations

### 🧮 **Practice Questions**
- 5 practice questions per mode
- Immediate feedback on answers
- Progress tracking
- Score calculation
- Completion certificates

## How It Works

### 1. **Mode Detection**
The system reads the student's preferred learning mode from `preferred_modes.csv`:
```csv
learner_id,preferred_mode,avg_frustration
1,kinesthetic,0.440
```

### 2. **Automatic Mode Assignment**
If a learner ID is not in the CSV, the system assigns a fallback mode:
- Learner ID 1: Kinesthetic
- Learner ID 2: Visual  
- Learner ID 3: Auditory
- Learner ID 4: Kinesthetic
- Learner ID 5: Visual

### 3. **Personalized Content Delivery**
- **Visual Mode**: Shows emojis, pictures, and visual representations
- **Kinesthetic Mode**: Provides interactive task descriptions
- **Auditory Mode**: Displays audio instruction text

## Usage Instructions

### Starting the Application

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python run_addition_app.py
   ```

3. **Access the Application**
   - Open your browser to: `http://localhost:5001`
   - The app will automatically start on port 5001

### Using the System

1. **Homepage**
   - Enter the Learner ID (1-5)
   - The system will automatically detect the preferred mode
   - Click "Start Learning" to begin

2. **Learning Examples**
   - View 5 teaching examples in the student's preferred mode
   - Each example includes:
     - Clear description
     - Visual/Interactive/Audio elements
     - Teacher explanation
     - Mathematical equation

3. **Practice Questions**
   - Answer 5 practice questions
   - Submit answers for immediate feedback
   - Track progress and score
   - Complete all questions to finish

## File Structure

```
Autism App/
├── app.py                          # Main Flask application
├── run_addition_app.py            # Application launcher
├── requirements.txt               # Python dependencies
├── preferred_modes.csv           # Student learning preferences
├── templates/
│   ├── index.html               # Homepage with mode selection
│   ├── addition_learning.html   # Teaching examples page
│   └── addition_practice.html   # Practice questions page
└── README_ADDITION_LEARNING.md  # This file
```

## Learning Mode Examples

### Visual Mode
- **Example**: "Show picture: 🍎🍎 (2 apples). Add another 🍎."
- **Visual Elements**: 🍎🍎 + 🍎 = 🍎🍎🍎
- **Teacher Text**: "2 apples plus 1 apple makes 3 apples."
- **Equation**: 2 + 1 = 3

### Kinesthetic Mode
- **Example**: "Drag 2 stars ⭐⭐ into the box. Now drag 1 more ⭐."
- **Task**: "Drag 2 stars, then 1 more, count total"
- **Teacher Text**: "2 plus 1 equals 3."
- **Equation**: 2 + 1 = 3

### Auditory Mode
- **Example**: "Listen carefully: You have 2 candies. Then I give you 1 more candy."
- **Audio Text**: "You have 2 candies. Then I give you 1 more candy. Altogether, you have 3."
- **Teacher Text**: "2 plus 1 equals 3."
- **Equation**: 2 + 1 = 3

## Practice Questions

### Visual Practice
- "You see 1 dog 🐶. Then I bring 2 more 🐶🐶. How many dogs in total?"
- "Look at these 3 apples 🍎🍎🍎. Then I add 1 more 🍎. How many now?"
- And 3 more similar questions...

### Kinesthetic Practice
- "Drag 2 stars ⭐⭐ into the box. Then drag 1 more ⭐. How many stars total?"
- "Move 3 apples 🍎🍎🍎 into the basket. Then add 2 more 🍎🍎. Count them."
- And 3 more similar questions...

### Auditory Practice
- "I say: 2… then 3 more. What number do you get?"
- "I clap 4 times 👏👏👏👏, then 1 more 👏. How many claps total?"
- And 3 more similar questions...

## Technical Details

### Dependencies
- **Flask**: Web framework for the application
- **Pandas**: Data manipulation for CSV reading
- **Jinja2**: Template engine for HTML rendering
- **Werkzeug**: WSGI utility library

### Routes
- `/`: Homepage with mode selection
- `/addition_learning`: Teaching examples page
- `/addition_practice`: Practice questions page
- `/audio/<filename>`: Audio file serving (for future use)

### Data Structure
The system uses Python dictionaries to store:
- Teaching examples for each mode
- Practice questions for each mode
- Student preferences and fallback modes

## Customization

### Adding New Students
1. Add entries to `preferred_modes.csv`:
   ```csv
   learner_id,preferred_mode,avg_frustration
   6,visual,0.0
   7,auditory,0.0
   ```

2. The system will automatically detect and use the new preferences

### Modifying Content
- Edit the `ADDITION_EXAMPLES` and `ADDITION_PRACTICE` dictionaries in `app.py`
- Add new examples or questions for each mode
- Customize emojis, descriptions, and mathematical content

### Adding New Learning Modes
1. Add new mode to the dictionaries
2. Update the fallback modes in `load_preferred_modes()`
3. Create corresponding HTML templates if needed

## Benefits for ASD Students

### 🧠 **Reduced Cognitive Load**
- Single learning mode prevents confusion
- Consistent presentation style
- Clear, structured progression

### 🎯 **Personalized Learning**
- Matches individual learning preferences
- Builds on strengths rather than weaknesses
- Increases engagement and motivation

### 📊 **Progress Tracking**
- Visual progress indicators
- Immediate feedback on answers
- Score tracking for motivation

### 🔄 **Repetitive Practice**
- Multiple examples reinforce concepts
- Practice questions build confidence
- Consistent mathematical patterns

## Future Enhancements

### Audio Integration
- Generate actual audio files for auditory mode
- Text-to-speech for dynamic content
- Audio feedback for correct/incorrect answers

### Interactive Elements
- Real drag-and-drop functionality for kinesthetic mode
- Touch screen support for mobile devices
- Gesture recognition for physical interactions

### Advanced Analytics
- Learning progress tracking over time
- Difficulty adjustment based on performance
- Parent/teacher reporting tools

### Multi-Subject Expansion
- Subtraction learning module
- Multiplication and division
- Geometry and measurement
- Problem-solving strategies

## Support and Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   lsof -i :5001
   kill -9 <PID>
   ```

2. **Template Not Found**
   - Ensure `templates/` directory exists
   - Check file permissions
   - Verify Flask app is running

3. **Preferred Mode Not Loading**
   - Check `preferred_modes.csv` format
   - Verify pandas installation
   - Check console for error messages

### Getting Help
- Check the console output for error messages
- Verify all dependencies are installed
- Ensure file paths are correct
- Test with different learner IDs

## Conclusion

The Addition Learning System provides a comprehensive, personalized approach to teaching mathematics to students with ASD. By focusing on individual learning preferences and providing structured, repetitive practice, the system helps build mathematical confidence and skills in an engaging, accessible way.

The modular design makes it easy to extend and customize for different students and subjects, while the automatic mode detection ensures each student gets the most appropriate learning experience for their needs.

