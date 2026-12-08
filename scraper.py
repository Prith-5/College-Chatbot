import requests
from bs4 import BeautifulSoup
import json

def scrape_college_info():
    """
    Scrapes key information from the Agni College website (if possible)
    and combines it with a comprehensive static knowledge base,
    then saves it to a JSON file.
    """
    url = "https://act.edu.in/"
    print(f"Initializing knowledge base...")
    
    knowledge_data = {}

    # --- Static Data Section ---
    # This section now contains the complete knowledge base.
    
    knowledge_data[('hello', 'hi', 'hey')] = {
        "text": "🤖 Hello! I'm the Agni College chatbot. How can I assist you today?",
        "suggestions": ["Placements", "Departments", "College Hours", "Contact Info"]
    }
    
    # *** MODIFIED THIS SECTION FOR CORRECT LOGIC ORDER ***
    # More specific placement questions are now listed BEFORE the general one.
    knowledge_data[('highest salary', 'highest package')] = {
        "text": "The highest salary package offered in the 2023-24 placement drive was ₹8 LPA.",
        "suggestions": ["Average Salary", "Top Companies", "Departments"]
    }
    knowledge_data[('average salary', 'average package')] = {
        "text": "The average salary package for the 2023 placement drive stood at ₹4.40 LPA. This has increased from previous years (₹4.20 LPA in 2022 and ₹3.50 LPA in 2021).",
        "suggestions": ["Highest Salary", "Top Companies", "Admissions"]
    }
    knowledge_data[('top companies', 'recruiters')] = {
        "text": "Some of the top companies that visited for the 2023-24 placements include Cognizant, TCS, Capgemini, Wipro, Concentrix, and HCL.",
        "suggestions": ["Highest Salary", "Average Salary", "Placements"]
    }
    # The general "placements" query is now last, so it only triggers if a more specific one isn't found.
    knowledge_data[('placement', 'salary', 'companies', 'recruiters', 'jobs')] = {
        "text": "The college has an excellent placement record with many top companies visiting. What specific details are you interested in?",
        "suggestions": ["Highest Salary", "Average Salary", "Top Companies"]
    }
    # *** END OF MODIFIED SECTION ***

    knowledge_data[('college hours', 'timing', 'working', 'leaves')] = {
        "text": "The college working hours are from 8:30 AM to 3:30 PM.",
        "suggestions": ["Bus Timings", "Admissions", "Departments"]
    }
    knowledge_data[('hod of aids', 'aids hod', 'head of aids', 'aids head', 'ishwarya')] = {
        "text": "The Head of the Artificial Intelligence and Data Science (AIDS) Department is Dr M.V.Ishwarya.",
        "suggestions": ["List all Departments", "College Hours", "Admissions"]
    }
    knowledge_data[('admission', 'apply', 'join', 'application')] = {
        "text": "Admissions for the next academic year typically open in May. For all details, please visit the official college website.",
        "suggestions": ["Official Website", "College Hours", "Contact Info"]
    }
    knowledge_data[('website', 'url', 'official', 'link')] = {
        "text": "The official college website is https://act.edu.in",
        "suggestions": ["Departments", "Admissions", "Contact Info"]
    }
    knowledge_data[('departments', 'courses', 'engineering', 'programs')] = {
        "text": "Agni College offers B.E./B.Tech in AIDS, CSE, IT, ECE, EEE, Mechanical, Mechatronics, Civil, Chemical, Biomedical, and Aerospace Engineering.",
        "suggestions": ["Who is the AIDS HOD?", "Admissions", "Hostel Facilities"]
    }
    knowledge_data[('hostel', 'accommodation', 'stay')] = {
        "text": "Yes, the college provides excellent hostel facilities for students.",
        "suggestions": ["Canteen Timings", "Sports Facilities", "Contact Info"]
    }
    knowledge_data[('canteen', 'cafeteria', 'food', 'mess')] = {
        "text": "The college canteen is open from 8:00 AM to 5:00 PM.",
        "suggestions": ["Hostel Facilities", "Sports Facilities", "College Hours"]
    }
    knowledge_data[('sports', 'ground', 'cricket', 'basketball', 'play')] = {
        "text": "The college has excellent sports facilities, including a large cricket ground with a smaller practice one, and two basketball courts.",
        "suggestions": ["Student Clubs", "Hostel Facilities", "Canteen Timings"]
    }
    knowledge_data[('clubs', 'student activities')] = {
        "text": "Yes, the college has many well-known student clubs for various technical and cultural activities.",
        "suggestions": ["Sports Facilities", "College Fests", "Departments"]
    }
    knowledge_data[('fest', 'ignite', 'agni-x', 'symposium', 'cultural')] = {
        "text": "The main college fests are AGNI-X, the technical symposium, and IGNITE, the annual cultural festival.",
        "suggestions": ["Student Clubs", "Departments", "Admissions"]
    }
    knowledge_data[('contact', 'phone', 'email', 'enquiry')] = {
        "text": "For admission enquiries, you can email admission@act.edu.in or call the office at +91 – 81221 24081.",
        "suggestions": ["Official Website", "College Hours", "Admissions"]
    }
    knowledge_data[('bus', 'transport', 'routes', 'travel')] = {
        "text": "Yes, the college provides extensive transport facilities with over 30 buses covering various routes. The bus departs from campus at 3:45 PM.",
        "suggestions": ["College Hours", "Contact Info", "Hostel Facilities"]
    }

    # --- Save the collected data to a JSON file ---
    try:
        with open("knowledge_base.json", "w") as f:
            string_key_data = {",".join(k): v for k, v in knowledge_data.items()}
            json.dump(string_key_data, f, indent=4)
            print("Success! Created/updated the knowledge_base.json file with new placement data.")
    except IOError as e:
        print(f"Error: Could not write to knowledge_base.json. Details: {e}")

if __name__ == "__main__":
    scrape_college_info()

