# generate_full_data.py
import json
from typing import Dict, Any

def generate_complete_timetable() -> Dict[str, Any]:
    """Generate complete timetable data from PDF content"""
    
    timetable_data = {}
    
    # ==================== BBA PROGRAM ====================
    
    # BBA-I (Page 2)
    timetable_data["BBA-I"] = {
        "department": "Business Administration",
        "semester": 1,
        "timetable": {
            "Monday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Creative Writing", "code": "FBC", "instructor": "MoC", "room": "R-208,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Creative Writing", "code": "FBC", "instructor": "MoC", "room": "R-208,B-II", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": None},
                {"slot": 4, "time": "12:10-13:00", "course": None},
                {"slot": 5, "time": "14:00-14:50", "course": None},
                {"slot": 6, "time": "14:50-15:40", "course": None},
                {"slot": 7, "time": "16:10-17:00", "course": None},
                {"slot": 8, "time": "17:00-17:50", "course": None},
                {"slot": 9, "time": "17:50-18:40", "course": None},
                {"slot": 10, "time": "18:40-20:00", "course": None}
            ],
            "Tuesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Social Psychology & Self-Development", "code": "ZD", "instructor": "TuD", "room": "R-209,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Social Psychology & Self-Development", "code": "ZD", "instructor": "TuD", "room": "R-209,B-II", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": None},
                {"slot": 4, "time": "12:10-13:00", "course": None},
                {"slot": 5, "time": "14:00-14:50", "course": None},
                {"slot": 6, "time": "14:50-15:40", "course": None},
                {"slot": 7, "time": "16:10-17:00", "course": None},
                {"slot": 8, "time": "17:00-17:50", "course": None},
                {"slot": 9, "time": "17:50-18:40", "course": None},
                {"slot": 10, "time": "18:40-20:00", "course": None}
            ],
            "Wednesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Principles of Accounting", "code": "DC", "instructor": "WeC", "room": "R-208,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Principles of Accounting", "code": "DC", "instructor": "WeC", "room": "R-208,B-II", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": None},
                {"slot": 4, "time": "12:10-13:00", "course": None},
                {"slot": 5, "time": "14:00-14:50", "course": None},
                {"slot": 6, "time": "14:50-15:40", "course": None},
                {"slot": 7, "time": "16:10-17:00", "course": None},
                {"slot": 8, "time": "17:00-17:50", "course": None},
                {"slot": 9, "time": "17:50-18:40", "course": None},
                {"slot": 10, "time": "18:40-20:00", "course": None}
            ],
            "Thursday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Ideology and Constitution of Pakistan", "code": "YAS", "instructor": "ThC", "room": "R-208,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Ideology and Constitution of Pakistan", "code": "YAS", "instructor": "ThC", "room": "R-208,B-II", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": None},
                {"slot": 4, "time": "12:10-13:00", "course": None},
                {"slot": 5, "time": "14:00-14:50", "course": None},
                {"slot": 6, "time": "14:50-15:40", "course": None},
                {"slot": 7, "time": "16:10-17:00", "course": None},
                {"slot": 8, "time": "17:00-17:50", "course": None},
                {"slot": 9, "time": "17:50-18:40", "course": None},
                {"slot": 10, "time": "18:40-20:00", "course": None}
            ],
            "Friday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Principles of Macroeconomics", "code": "DFr", "instructor": "FrC", "room": "R-209,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Principles of Macroeconomics", "code": "DFr", "instructor": "FrC", "room": "R-209,B-II", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": None},
                {"slot": 4, "time": "12:10-13:00", "course": None},
                {"slot": 5, "time": "14:00-14:50", "course": None},
                {"slot": 6, "time": "14:50-15:40", "course": None},
                {"slot": 7, "time": "16:10-17:00", "course": None},
                {"slot": 8, "time": "17:00-17:50", "course": None},
                {"slot": 9, "time": "17:50-18:40", "course": None},
                {"slot": 10, "time": "18:40-20:00", "course": None}
            ]
        }
    }
    
    # BBA-III (Page 4)
    timetable_data["BBA-III"] = {
        "department": "Business Administration",
        "semester": 3,
        "timetable": {
            "Monday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Business Research Methods", "code": "D", "instructor": "A", "room": "R-107,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Business Research Methods", "code": "D", "instructor": "A", "room": "R-107,B-II", "section": "", "group": ""}},
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Business Research Methods", "code": "D", "instructor": "A", "room": "R-107,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Business Research Methods", "code": "D", "instructor": "A", "room": "R-107,B-II", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Business Ethics/CSR", "code": "B", "instructor": "C", "room": "R-302,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Business Ethics/CSR", "code": "B", "instructor": "C", "room": "R-302,B-II", "section": "", "group": ""}},
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Business Ethics/CSR", "code": "B", "instructor": "C", "room": "R-302,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Business Ethics/CSR", "code": "B", "instructor": "C", "room": "R-302,B-II", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "HR", "code": "DRH", "instructor": "", "room": "R-213,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "HR", "code": "DRH", "instructor": "", "room": "R-213,B-II", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Business Research Methods", "code": "D", "instructor": "B", "room": "R-107,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Business Research Methods", "code": "D", "instructor": "B", "room": "R-107,B-II", "section": "", "group": ""}},
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Business Research Methods", "code": "D", "instructor": "B", "room": "R-107,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Business Research Methods", "code": "D", "instructor": "B", "room": "R-107,B-II", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Business Ethics/CSR", "code": "B", "instructor": "C", "room": "R-302,B-II", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Business Ethics/CSR", "code": "B", "instructor": "C", "room": "R-302,B-II", "section": "", "group": ""}},
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Business Ethics/CSR", "code": "B", "instructor": "C", "room": "R-302,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Business Ethics/CSR", "code": "B", "instructor": "C", "room": "R-302,B-II", "section": "", "group": ""}},
            ]
        }
    }
    
    # BBA-V (Page 5-6)
    timetable_data["BBA-V"] = {
        "department": "Business Administration",
        "semester": 5,
        "timetable": {
            "Monday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Principles of Macroeconomics", "code": "D", "instructor": "", "room": "R-306, B-1", "section": "A", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Principles of Macroeconomics", "code": "D", "instructor": "", "room": "R-306, B-1", "section": "A", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Quantitative Reasoning", "code": "DR", "instructor": "", "room": "R-306, B-1", "section": "A", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Statistics", "code": "GMS", "instructor": "", "room": "R-307, B-1", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Civics and Community Engagement", "code": "D", "instructor": "", "room": "R-308, B-1", "section": "A", "group": ""}},
                {"slot": 4, "time": "12:10-13:00", "course": {"name": "Quantitative Reasoning", "code": "M", "instructor": "", "room": "R-306, B-1", "section": "A", "group": ""}},
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Principles of Macroeconomics", "code": "D", "instructor": "", "room": "R-307, B-1", "section": "B", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Ideology and Constitution of Pakistan", "code": "YAS", "instructor": "", "room": "R-308, B-1", "section": "A", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Intermediate Fin Acc", "code": "DMS", "instructor": "", "room": "R-306, B-1", "section": "A", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Intermediate Fin Acc", "code": "DMS", "instructor": "", "room": "R-306, B-1", "section": "A", "group": ""}},
            ],
            "Thursday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Civics and Community Engagement", "code": "D", "instructor": "", "room": "R-307, B-1", "section": "B", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Principles of Management", "code": "DABM", "instructor": "", "room": "R-307, B-1", "section": "B", "group": ""}},
            ],
            "Friday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Intermediate Fin Acc", "code": "DMS", "instructor": "", "room": "R-307, B-1", "section": "A", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Principles of Management", "code": "DABM", "instructor": "", "room": "R-306, B-1", "section": "B", "group": ""}},
            ]
        }
    }
    
    # BBA-VII (Page 7)
    timetable_data["BBA-VII"] = {
        "department": "Business Administration",
        "semester": 7,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Company laws (257 Sections)", "code": "D", "instructor": "", "room": "R-310,B-II", "section": "B", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Company laws (257 Sections)", "code": "D", "instructor": "", "room": "R-310,B-II", "section": "B", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Principles of Taxation", "code": "RK", "instructor": "", "room": "R-310,B-II", "section": "B", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Principles of Taxation", "code": "RK", "instructor": "", "room": "R-310,B-II", "section": "B", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "BC & Report Writing, English-IV", "code": "RH", "instructor": "", "room": "R-309,B-II", "section": "B", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Fundamentals of Auditing", "code": "W", "instructor": "", "room": "R-310,B-II", "section": "B", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Company laws (257 Sections)", "code": "D", "instructor": "", "room": "R-309,B-II", "section": "A", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "BC & Report Writing, English-IV", "code": "RH", "instructor": "", "room": "R-310,B-II", "section": "B", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Fundamentals of Auditing", "code": "W", "instructor": "", "room": "R-309,B-II", "section": "A", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Financial Institution and Markets", "code": "A", "instructor": "", "room": "R-310,B-II", "section": "A", "group": ""}},
            ]
        }
    }
    
    # BBA-VII (Advanced) - Page 8
    timetable_data["BBA-VII-Advanced"] = {
        "department": "Business Administration",
        "semester": 7,
        "timetable": {
            "Monday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Corporate Risk Management", "code": "M", "instructor": "", "room": "R-311,B-II", "section": "A", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Corporate Risk Management", "code": "M", "instructor": "", "room": "R-311,B-II", "section": "A", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Advanced Corporate Financial Reporting", "code": "S", "instructor": "", "room": "R-312,B-II", "section": "B", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Advanced Corporate Financial Reporting", "code": "S", "instructor": "", "room": "R-312,B-II", "section": "B", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Applied Corporate laws & Secretarial Practices", "code": "S", "instructor": "", "room": "R-311,B-II", "section": "B", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Applied Corporate laws & Secretarial Practices", "code": "S", "instructor": "", "room": "R-311,B-II", "section": "B", "group": ""}},
            ],
            "Thursday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Corporate Risk Management", "code": "M", "instructor": "", "room": "R-312,B-II", "section": "B", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Corporate Risk Management", "code": "M", "instructor": "", "room": "R-312,B-II", "section": "B", "group": ""}},
            ],
            "Friday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Applied Corporate laws & Secretarial Practices", "code": "D", "instructor": "", "room": "R-311,B-II", "section": "A", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Auditing & Assurance and related services", "code": "M", "instructor": "", "room": "R-311,B-II", "section": "A", "group": ""}},
            ]
        }
    }
    
    # BBA-VII (Agribusiness) - Page 10
    timetable_data["BBA-VII-Agribusiness"] = {
        "department": "Business Administration",
        "semester": 7,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Principles of Agricultural Marketing", "code": "FMK", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Principles of Agricultural Marketing", "code": "BMK", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Business Finance", "code": "D", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Business Finance", "code": "D", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "HRM in Agriculture", "code": "DRH", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "HRM in Agriculture", "code": "DMMS", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Business Research Methods", "code": "S", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Business Research Methods", "code": "S", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
            ]
        }
    }
    
    # ==================== BS COMPUTER SCIENCE PROGRAM ====================
    
    # BS-II(CS)-D (Page 15)
    timetable_data["BS-II(CS)-D"] = {
        "department": "Computer Science",
        "semester": 2,
        "timetable": {
            "Monday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Expository Writing", "code": "B", "instructor": "DT", "room": "R-006, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Expository Writing", "code": "B", "instructor": "DT", "room": "R-006, B-V", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Database Systems", "code": "D", "instructor": "A", "room": "R-006, B-V", "section": "", "group": ""}},
                {"slot": 4, "time": "12:10-13:00", "course": {"name": "Database Systems", "code": "D", "instructor": "A", "room": "R-006, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Database Systems(Lab)", "code": "A", "instructor": "", "room": "R-103, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Database Systems(Lab)", "code": "A", "instructor": "", "room": "R-103, B-V", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Calculus and Analytic Geometry", "code": "AP", "instructor": "", "room": "R-006, B-V", "section": "", "group": ""}},
                {"slot": 4, "time": "12:10-13:00", "course": {"name": "Additional Mathematics-II", "code": "R", "instructor": "", "room": "R-006, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Applied Physics", "code": "F", "instructor": "Y", "room": "R-005, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Applied Physics", "code": "F", "instructor": "Y", "room": "R-005, B-V", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Applied Physics(Lab)", "code": "F", "instructor": "", "room": "R-306,B-III", "section": "", "group": ""}},
                {"slot": 4, "time": "12:10-13:00", "course": {"name": "Applied Physics(Lab)", "code": "F", "instructor": "", "room": "R-306,B-III", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Object-Oriented Programming", "code": "J", "instructor": "", "room": "R-005, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Object-Oriented Programming", "code": "J", "instructor": "", "room": "R-005, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Object Oriented Programming(Lab)", "code": "SH", "instructor": "", "room": "R-208, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Object Oriented Programming(Lab)", "code": "SH", "instructor": "", "room": "R-208, B-V", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Comparative Religion", "code": "DPK", "instructor": "", "room": "R-001, B-V", "section": "", "group": "Group 2"}},
            ]
        }
    }
    
    # BS-II(CS)-E (Page 16)
    timetable_data["BS-II(CS)-E"] = {
        "department": "Computer Science",
        "semester": 2,
        "timetable": {
            "Monday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Expository Writing", "code": "K", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Expository Writing", "code": "K", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Database Systems", "code": "D", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
                {"slot": 4, "time": "12:10-13:00", "course": {"name": "Database Systems", "code": "D", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Database Systems(Lab)", "code": "M", "instructor": "", "room": "R-011, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Database Systems(Lab)", "code": "M", "instructor": "", "room": "R-011, B-V", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Calculus and Analytic Geometry", "code": "AP", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
                {"slot": 4, "time": "12:10-13:00", "course": {"name": "Additional Mathematics-II", "code": "R", "instructor": "", "room": "R-006, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Applied Physics", "code": "EVB", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Applied Physics", "code": "EVB", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Fahm-e-Quran – I", "code": "M", "instructor": "", "room": "R-005, B-V", "section": "", "group": "Group 1"}},
            ],
            "Thursday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Object-Oriented Programming", "code": "J", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Object-Oriented Programming", "code": "J", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Object Oriented Programming(Lab)", "code": "SH", "instructor": "", "room": "R-010, B-V", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Object Oriented Programming(Lab)", "code": "SH", "instructor": "", "room": "R-010, B-V", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Comparative Religion", "code": "DPK", "instructor": "", "room": "R-001, B-V", "section": "", "group": "Group 2"}},
            ]
        }
    }
    
    # BS-IV(CS,AI)-B (Page 19)
    timetable_data["BS-IV(CS,AI)-B"] = {
        "department": "Computer Science",
        "semester": 4,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Software Design & Architecture", "code": "B", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Software Design & Architecture", "code": "B", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Information Security", "code": "I", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Information Security", "code": "I", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Probability and Statistics", "code": "AR", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Probability and Statistics", "code": "AR", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Theory of Automata", "code": "SAS", "instructor": "", "room": "R-203, B-V", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Theory of Automata", "code": "SAS", "instructor": "", "room": "R-203, B-V", "section": "", "group": ""}},
                {"slot": 9, "time": "17:50-18:40", "course": {"name": "Advanced Database Management Systems", "code": "S", "instructor": "", "room": "R-203, B-V", "section": "", "group": ""}},
                {"slot": 10, "time": "18:40-20:00", "course": {"name": "Advanced Database Management Systems", "code": "S", "instructor": "", "room": "R-203, B-V", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Artificial Intelligence-Lab", "code": "M", "instructor": "", "room": "R-103, B-V", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Artificial Intelligence-Lab", "code": "M", "instructor": "", "room": "R-103, B-V", "section": "", "group": ""}},
                {"slot": 9, "time": "17:50-18:40", "course": {"name": "Advanced Database Management Systems-Lab", "code": "S", "instructor": "", "room": "R-010, B-V", "section": "", "group": ""}},
                {"slot": 10, "time": "18:40-20:00", "course": {"name": "Advanced Database Management Systems-Lab", "code": "S", "instructor": "", "room": "R-010, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Computer Organization and Assembly Language-Lab", "code": "RS", "instructor": "", "room": "R-105, B-V", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Computer Organization and Assembly Language-Lab", "code": "RS", "instructor": "", "room": "R-105, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # BS-VI(CS)-C (Page 28)
    timetable_data["BS-VI(CS)-C"] = {
        "department": "Computer Science",
        "semester": 6,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Enterprise Application Development", "code": "KH", "instructor": "", "room": "R-301, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Enterprise Application Development", "code": "KH", "instructor": "", "room": "R-301, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Theory of Automata", "code": "M", "instructor": "", "room": "R-208, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Theory of Automata", "code": "M", "instructor": "", "room": "R-208, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Artificial Intelligence", "code": "DAB", "instructor": "", "room": "R-308, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Artificial Intelligence", "code": "DAB", "instructor": "", "room": "R-308, B-V", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Design and Analysis of Algorithms", "code": "M", "instructor": "", "room": "R-308, B-V", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Design and Analysis of Algorithms", "code": "M", "instructor": "", "room": "R-308, B-V", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Design and Analysis of Algorithms", "code": "M", "instructor": "", "room": "R-003, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Design and Analysis of Algorithms", "code": "M", "instructor": "", "room": "R-003, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Information Security", "code": "D", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Information Security", "code": "D", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Artificial Intelligence-Lab", "code": "M", "instructor": "", "room": "R-011, B-V", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Artificial Intelligence-Lab", "code": "M", "instructor": "", "room": "R-011, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # BS-VI(CS)-D (Page 29)
    timetable_data["BS-VI(CS)-D"] = {
        "department": "Computer Science",
        "semester": 6,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Enterprise Application Development", "code": "KH", "instructor": "", "room": "R-105, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Enterprise Application Development", "code": "KH", "instructor": "", "room": "R-105, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Information Security", "code": "D", "instructor": "", "room": "R-006, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Information Security", "code": "D", "instructor": "", "room": "R-006, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Theory of Automata", "code": "M", "instructor": "", "room": "R-308, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Theory of Automata", "code": "M", "instructor": "", "room": "R-308, B-V", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Design and Analysis of Algorithms", "code": "M", "instructor": "", "room": "R-308, B-V", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Design and Analysis of Algorithms", "code": "M", "instructor": "", "room": "R-308, B-V", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Artificial Intelligence", "code": "DAB", "instructor": "", "room": "R-106, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Artificial Intelligence", "code": "DAB", "instructor": "", "room": "R-106, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Artificial Intelligence-Lab", "code": "M", "instructor": "", "room": "R-011, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Artificial Intelligence-Lab", "code": "M", "instructor": "", "room": "R-011, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # BS-VI(CS)-E (Page 30)
    timetable_data["BS-VI(CS)-E"] = {
        "department": "Computer Science",
        "semester": 6,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Theory of Automata", "code": "M", "instructor": "", "room": "R-207, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Theory of Automata", "code": "M", "instructor": "", "room": "R-207, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Information Security", "code": "D", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Information Security", "code": "D", "instructor": "", "room": "R-012, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Enterprise Application Development", "code": "KH", "instructor": "", "room": "R-106, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Enterprise Application Development", "code": "KH", "instructor": "", "room": "R-106, B-V", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Artificial Intelligence", "code": "D", "instructor": "", "room": "R-010, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Artificial Intelligence", "code": "D", "instructor": "", "room": "R-010, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # BS-VI(CS)-F (Page 31)
    timetable_data["BS-VI(CS)-F"] = {
        "department": "Computer Science",
        "semester": 6,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Artificial Intelligence", "code": "D", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Artificial Intelligence", "code": "D", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Artificial Intelligence-Lab", "code": "IS", "instructor": "", "room": "Lab-2, R-3, B-I", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Artificial Intelligence-Lab", "code": "IS", "instructor": "", "room": "Lab-2, R-3, B-I", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Information Security", "code": "H", "instructor": "", "room": "R-206, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Information Security", "code": "H", "instructor": "", "room": "R-206, B-V", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Enterprise Application Development", "code": "KH", "instructor": "", "room": "R-209, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Enterprise Development", "code": "KH", "instructor": "", "room": "R-209, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Design and Analysis of Algorithms", "code": "M", "instructor": "", "room": "R-307, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Design and Analysis of Algorithms", "code": "M", "instructor": "", "room": "R-307, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # BS-VIII(CS)-D (Page 37)
    timetable_data["BS-VIII(CS)-D"] = {
        "department": "Computer Science",
        "semester": 8,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Parallel & Distributed Computing", "code": "D", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Parallel & Distributed Computing", "code": "D", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Computer Vision", "code": "D", "instructor": "", "room": "R-105, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Computer Vision", "code": "D", "instructor": "", "room": "R-105, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Mobile Application and Development", "code": "NS", "instructor": "", "room": "R-107, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Mobile Application and Development", "code": "NS", "instructor": "", "room": "R-107, B-V", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Human Computer Interaction", "code": "D", "instructor": "", "room": "R-301, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Human Computer Interaction", "code": "D", "instructor": "", "room": "R-301, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "FYP", "code": "", "instructor": "", "room": "", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "FYP", "code": "", "instructor": "", "room": "", "section": "", "group": ""}},
            ]
        }
    }
    
    # ==================== BE ELECTRICAL ENGINEERING ====================
    
    # BE-II(EE)-A (Page 40)
    timetable_data["BE-II(EE)-A"] = {
        "department": "Electrical Engineering",
        "semester": 2,
        "timetable": {
            "Monday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Ethics", "code": "AM", "instructor": "", "room": "R-502,B-III", "section": "", "group": "Group 2"}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Tafheem ul Quran I", "code": "M", "instructor": "", "room": "R-401,B-III", "section": "", "group": "Group 1"}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Programing For Engineers (Lab)", "code": "DAA", "instructor": "", "room": "R-307,B-III", "section": "", "group": ""}},
                {"slot": 4, "time": "12:10-13:00", "course": {"name": "Programing For Engineers (Lab)", "code": "DAA", "instructor": "", "room": "R-307,B-III", "section": "", "group": ""}},
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Linear Algebra and Differential Equation", "code": "D", "instructor": "", "room": "R-502,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Linear Algebra and Differential Equation", "code": "D", "instructor": "", "room": "R-502,B-III", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Programing for Engineers", "code": "DAA", "instructor": "", "room": "R-307,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Programing for Engineers", "code": "DAA", "instructor": "", "room": "R-307,B-III", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Linear Circuit Analysis(Lab)", "code": "F", "instructor": "Y", "room": "R-506,B-III", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Linear Circuit Analysis(Lab)", "code": "F", "instructor": "Y", "room": "R-506,B-III", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Linear Circuit Analysis", "code": "F", "instructor": "", "room": "R-508,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Linear Circuit Analysis", "code": "F", "instructor": "", "room": "R-508,B-III", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Computer Aided Design", "code": "EA", "instructor": "", "room": "R-308,B-III", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Computer Aided Design", "code": "EA", "instructor": "", "room": "R-308,B-III", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 1, "time": "09:00-09:50", "course": {"name": "Communication and Presentation Skills", "code": "D", "instructor": "", "room": "R-401,B-III", "section": "", "group": ""}},
                {"slot": 2, "time": "09:50-10:40", "course": {"name": "Communication and Presentation Skills", "code": "D", "instructor": "", "room": "R-401,B-III", "section": "", "group": ""}},
                {"slot": 3, "time": "11:10-12:00", "course": {"name": "Islamic Studies", "code": "DPK", "instructor": "", "room": "R-507,B-III", "section": "", "group": "Group 1"}},
            ]
        }
    }
    
    # BE-VI(EE) (Page 43)
    timetable_data["BE-VI(EE)"] = {
        "department": "Electrical Engineering",
        "semester": 6,
        "timetable": {
            "Monday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Control Systems - Lab", "code": "D", "instructor": "", "room": "R-302,B-III", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Control Systems - Lab", "code": "D", "instructor": "", "room": "R-302,B-III", "section": "", "group": ""}},
                {"slot": 9, "time": "17:50-18:40", "course": {"name": "Control Systems", "code": "D", "instructor": "", "room": "R-507,B-III", "section": "", "group": ""}},
                {"slot": 10, "time": "18:40-20:00", "course": {"name": "Control Systems", "code": "D", "instructor": "", "room": "R-507,B-III", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Power Electronics - Lab", "code": "D", "instructor": "", "room": "R-306,B-III", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Power Electronics - Lab", "code": "D", "instructor": "", "room": "R-306,B-III", "section": "", "group": ""}},
                {"slot": 9, "time": "17:50-18:40", "course": {"name": "Control Systems", "code": "D", "instructor": "", "room": "R-507,B-III", "section": "", "group": ""}},
                {"slot": 10, "time": "18:40-20:00", "course": {"name": "Control Systems", "code": "D", "instructor": "", "room": "R-507,B-III", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Engineering Economics & Management", "code": "D", "instructor": "", "room": "R-406,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Engineering Economics & Management", "code": "D", "instructor": "", "room": "R-406,B-III", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Communication Systems - Lab", "code": "D", "instructor": "", "room": "R-307,B-III", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Communication Systems - Lab", "code": "D", "instructor": "", "room": "R-307,B-III", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Power Electronics", "code": "D", "instructor": "", "room": "R-406,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Power Electronics", "code": "D", "instructor": "", "room": "R-406,B-III", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Artificial Intelligence", "code": "DAB", "instructor": "", "room": "R-308,B-III", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Artificial Intelligence", "code": "DAB", "instructor": "", "room": "R-308,B-III", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Communication Systems", "code": "D", "instructor": "", "room": "R-406,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Communication Systems", "code": "D", "instructor": "", "room": "R-406,B-III", "section": "", "group": ""}},
            ]
        }
    }
    
    # BE-VIII(Power) (Page 44)
    timetable_data["BE-VIII(Power)"] = {
        "department": "Electrical Engineering",
        "semester": 8,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Power System Protection", "code": "D", "instructor": "", "room": "R-407,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Power System Protection", "code": "D", "instructor": "", "room": "R-407,B-III", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Power System Protection(Lab)", "code": "D", "instructor": "", "room": "R-210,B-III", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Power System Protection(Lab)", "code": "D", "instructor": "", "room": "R-210,B-III", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Power System Stability & Control", "code": "DHMM", "instructor": "", "room": "R-407,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Power System Stability & Control", "code": "DHMM", "instructor": "", "room": "R-407,B-III", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Power Systems Stability & Control - Lab", "code": "DHMM", "instructor": "", "room": "R-210,B-III", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Power Systems Stability & Control - Lab", "code": "DHMM", "instructor": "", "room": "R-210,B-III", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Project Management", "code": "D", "instructor": "", "room": "R-407,B-III", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Project Management", "code": "D", "instructor": "", "room": "R-407,B-III", "section": "", "group": ""}},
            ]
        }
    }
    
    # ==================== BS MEDIA STUDIES ====================
    
    # BS-Media-II (Page 55)
    timetable_data["BS-Media-II"] = {
        "department": "Media Studies",
        "semester": 2,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Introduction to Sociology/Philosophy", "code": "D", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Introduction to Sociology/Philosophy", "code": "D", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Introduction to Environmental Sciences", "code": "S", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Introduction to Environmental Sciences", "code": "S", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Expository Writing", "code": "A", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Expository Writing", "code": "A", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Ideology and Constitution of Pakistan", "code": "YAS", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Ideology and Constitution of Pakistan", "code": "YAS", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "History of Mass Media", "code": "AF", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "History of Mass Media", "code": "AF", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Introduction to Gender Studies", "code": "AT", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Introduction to Gender Studies", "code": "AT", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # BS-Media-IV (Page 56)
    timetable_data["BS-Media-IV"] = {
        "department": "Media Studies",
        "semester": 4,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Introduction to Film and Theatre", "code": "A", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Introduction to Film and Theatre", "code": "A", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "English for Journalism", "code": "S", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "English for Journalism", "code": "S", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Social Media Networks Culture", "code": "SMS", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Digital Audio/Video", "code": "A", "instructor": "", "room": "R-011, B-V", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Digital Audio/Video", "code": "A", "instructor": "", "room": "R-011, B-V", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Introduction to Advertising and Public Relations", "code": "D", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Introduction to Advertising and Public Relations", "code": "D", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Contemporary World Media", "code": "A", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Contemporary World Media", "code": "A", "instructor": "", "room": "R-306, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # BS-Media-VI (Page 57)
    timetable_data["BS-Media-VI"] = {
        "department": "Media Studies",
        "semester": 6,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Introduction to Innovation & Entrepreneurship", "code": "D", "instructor": "", "room": "R-307, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Introduction to Innovation & Entrepreneurship", "code": "D", "instructor": "", "room": "R-307, B-V", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Development Communication", "code": "SAS", "instructor": "", "room": "R-307, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Development Communication", "code": "SAS", "instructor": "", "room": "R-307, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Introduction to Conflict Reporting", "code": "A", "instructor": "", "room": "R-307, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Introduction to Conflict Reporting", "code": "A", "instructor": "", "room": "R-307, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # ==================== BS MATHEMATICS ====================
    
    # BS-IV(Maths) (Page 52)
    timetable_data["BS-IV(Maths)"] = {
        "department": "Mathematics",
        "semester": 4,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Introduction to Topology", "code": "DIA", "instructor": "", "room": "R-9,B-I", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Introduction to Topology", "code": "DIA", "instructor": "", "room": "R-9,B-I", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Technical Writing", "code": "B", "instructor": "", "room": "R-18, B-I", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Technical Writing", "code": "B", "instructor": "", "room": "R-18, B-I", "section": "", "group": ""}},
                {"slot": 7, "time": "16:10-17:00", "course": {"name": "Mathematics of Data Science", "code": "UK", "instructor": "", "room": "R-18, B-I", "section": "", "group": ""}},
                {"slot": 8, "time": "17:00-17:50", "course": {"name": "Mathematics of Data Science", "code": "UK", "instructor": "", "room": "R-18, B-I", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Real Analysis", "code": "DJB", "instructor": "", "room": "R-9,B-I", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Real Analysis", "code": "DJB", "instructor": "", "room": "R-9,B-I", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Real Analysis", "code": "DJB", "instructor": "", "room": "R-9,B-I", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Real Analysis", "code": "DJB", "instructor": "", "room": "R-9,B-I", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Introduction to Sociology/Philosophy", "code": "I", "instructor": "", "room": "R-19, B-I", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Introduction to Sociology/Philosophy", "code": "I", "instructor": "", "room": "R-19, B-I", "section": "", "group": ""}},
            ]
        }
    }
    
    # ==================== BS PHYSICAL EDUCATION ====================
    
    # BS(PE&SS)-II (Page 68)
    timetable_data["BS(PE&SS)-II"] = {
        "department": "Physical Education",
        "semester": 2,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Rules and Techniques of Games-II (Hockey, Tennis)-Pr", "code": "ZA", "instructor": "", "room": "R-1, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Rules and Techniques of Games-II (Hockey, Tennis)-Pr", "code": "ZA", "instructor": "", "room": "R-1, PC", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Expository Writing", "code": "A", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Expository Writing", "code": "A", "instructor": "", "room": "R-305, B-V", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Rules and Techniques of Athletics-II (High Jump and Javelin Throw)-Pr", "code": "GH", "instructor": "", "room": "R-1, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Rules and Techniques of Athletics-II (High Jump and Javelin Throw)-Pr", "code": "GH", "instructor": "", "room": "R-1, PC", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Quantitative Reasoning-II", "code": "M", "instructor": "", "room": "R-1, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Quantitative Reasoning-II", "code": "M", "instructor": "", "room": "R-1, PC", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Fehm-e-Quran-II", "code": "M", "instructor": "", "room": "R-1, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Fehm-e-Quran-II", "code": "M", "instructor": "", "room": "R-1, PC", "section": "", "group": ""}},
            ]
        }
    }
    
    # BS(PE&SS)-VIII (Page 69)
    timetable_data["BS(PE&SS)-VIII"] = {
        "department": "Physical Education",
        "semester": 8,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Sports Medicine", "code": "MHD", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Sports Medicine", "code": "MHD", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
            ],
            "Tuesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Adapted Physical Education", "code": "GH", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Adapted Physical Education", "code": "GH", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Sports Entreprenuership", "code": "SK", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Sports Entreprenuership", "code": "SK", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
            ],
            "Thursday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Curriculum Development in Physical Education", "code": "NAK", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Curriculum Development in Physical Education", "code": "NAK", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Research Project", "code": "MHD", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Research Project", "code": "MHD", "instructor": "", "room": "R-2, PC", "section": "", "group": ""}},
            ]
        }
    }
    
    # ==================== GRADUATE PROGRAMS ====================
    
    # MS (Mgt)-I (Page 70)
    timetable_data["MS (Mgt)-I"] = {
        "department": "Management Sciences",
        "semester": 1,
        "timetable": {
            "Monday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Business Calculus & Statistical Inference", "code": "DNG", "instructor": "", "room": "R-214,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Business Calculus & Statistical Inference", "code": "DNG", "instructor": "", "room": "R-214,B-II", "section": "", "group": ""}},
            ],
            "Wednesday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Remedial English/Scientific Report Writing", "code": "MS", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Remedial English/Scientific Report Writing", "code": "MS", "instructor": "", "room": "R-110,B-II", "section": "", "group": ""}},
            ],
            "Friday": [
                {"slot": 5, "time": "14:00-14:50", "course": {"name": "Research Methodology", "code": "DGM", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
                {"slot": 6, "time": "14:50-15:40", "course": {"name": "Research Methodology", "code": "DGM", "instructor": "", "room": "R-201, B-V", "section": "", "group": ""}},
            ]
        }
    }
    
    # Fill in empty slots for all classes
    def fill_empty_slots(data):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
        slot_times = {
            1: "09:00-09:50", 2: "09:50-10:40", 3: "11:10-12:00",
            4: "12:10-13:00", 5: "14:00-14:50", 6: "14:50-15:40",
            7: "16:10-17:00", 8: "17:00-17:50", 9: "17:50-18:40", 10: "18:40-20:00"
        }
        
        for class_name, class_info in data.items():
            for day in days:
                if day not in class_info['timetable']:
                    class_info['timetable'][day] = []
                
                existing_slots = {slot['slot'] for slot in class_info['timetable'][day] if 'slot' in slot}
                for slot_num in range(1, 11):
                    if slot_num not in existing_slots:
                        class_info['timetable'][day].append({
                            "slot": slot_num,
                            "time": slot_times[slot_num],
                            "course": None
                        })
                
                class_info['timetable'][day].sort(key=lambda x: x['slot'])
        
        return data
    
    return fill_empty_slots(timetable_data)

if __name__ == "__main__":
    data = generate_complete_timetable()
    with open("timetable_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Generated timetable with {len(data)} classes")
    print("Classes:", list(data.keys()))