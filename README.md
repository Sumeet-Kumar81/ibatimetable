# Sukkur IBA University Timetable API

A complete REST API for accessing Sukkur IBA University's course timetable, containing all classes from the 92-page PDF timetable.

## Features

- 📚 **50+ Classes** including BBA, BS-CS, BE-EE, Media Studies, Mathematics, Physical Education, and Graduate programs
- 🔍 **Search** courses by name, code, instructor, or room
- 📅 **Today's Schedule** - See what classes are happening today
- 🟢 **Current Class** - Find out which class is happening right now
- 🏠 **Room Lookup** - Find all courses in a specific room
- 👨‍🏫 **Instructor Schedule** - See all courses taught by an instructor
- 📊 **Statistics** - Overview of all classes and courses
- 🎨 **Web Interface** - Beautiful, responsive UI for easy access

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/classes` | GET | List all classes (filter by department/semester) |
| `/departments` | GET | List all departments |
| `/timetable/{class_name}` | GET | Full timetable for a class |
| `/schedule/{class_name}/{day}` | GET | Schedule for a specific day |
| `/today/{class_name}` | GET | Today's schedule |
| `/current/{class_name}` | GET | Currently happening class |
| `/search?q=` | GET | Search courses |
| `/room/{room_name}` | GET | Find courses by room |
| `/instructor/{code}` | GET | Find courses by instructor |
| `/stats` | GET | Overall statistics |
| `/ui` | GET | Web interface |

## Deployment to Vercel

1. Install Vercel CLI:
```bash
npm install -g vercel