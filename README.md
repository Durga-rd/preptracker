A Flask-based Resume Analysis API that evaluates resumes by extracting key information and comparing candidate skills with predefined required skills. The system uses Natural Language Processing (NLP) and fuzzy matching to identify relevant skills, calculate match scores and generate resume insights.
The analyzer can accept JSON input or .txt resume files, process the content and return structured analysis results.

Technologies Used
•	Python
•	Flask
•	spaCy
•	RapidFuzz
•	JSON
•	REST API
•	Database integration (via utils.database) – pyodbc

Running the Application
Start the Flask server:
resume_service.py
Server will run at:
http://127.0.0.1:5000

API Endpoints
1. Check Service Status
GET /resume-score  - happy path
Response
{
  "message": "Resume analyzer is running"
}

2. Analyze Resume
POST /analyze-resume
Valid file formats which can be sent:
•	JSON input
•	.txt file upload

JSON Example
Request
{
  "resume_text": "John Doe Python developer with experience in Flask and SQL"
}
Response
{
  "candidate_name": "John Doe",
  "word_count": 50,
  "matched_skills": ["Python", "SQL"],
  "match_score": 40.0,
  "fuzzy_match_score": 60.0,
  "entities": {
    "locations": ["Chennai"],
    "organizations": ["Novacis”]
  },
  "warnings": []
}

File Upload Example
Using Postman:
•	Method: POST
•	Body: form-data
•	Key: file
•	Upload .txt resume

3. View Past Analysis
GET /past-analysis
Response
{
  "result": [
    {
      "candidate_name": "John Doe",
      "match_score": 50
    }
  ]
}

Resume Validation Checks
The analyzer warns when:
•	Resume is too short
•	No required skills are matched
•	Location not found

4. Invalid Route check (unhappy path):
If a client requests a route that does not exist, the API returns a structured JSON response
Request
GET /invalid-route
Response
{
  "message": "The requested route does not exist"
}
Status Code: 404 Not Found

Errors and Exceptions:
Invalid File Handling
The /analyze-resume endpoint supports JSON input or .txt file uploads only

Example validation in the service:
if not file.filename.endswith(".txt"):
    return jsonify({"error": "only .txt files are allowed"}), 400
Example response
{
  "error": "only .txt files are allowed"
}
Status Code: 400 Bad Request

Empty File or Missing File
If a file is expected but not provided or the filename is empty, the API returns an error.
Example validation:
if file.filename == "":
    return jsonify({"error": "No file selected"}), 400
Example response
{
  "error": "No file selected"
}

Empty Json:
If the json is empty then
Example response
{
error":"Empty Json"
}

 Exception Handling
The application uses try–except blocks to handle runtime errors during resume processing.
This prevents the server from crashing and ensures users receive meaningful error 
ValueError
Response example
{
  "error": "required skills is empty"
}
Status Code: 400 Bad Request
General Exception (Server-side errors)
Handles unexpected issues during processing.
Response example
{
  "error": "Internal server error"
}
Status Code: 500 Internal Server Error

Configuration
Skills, cities, and organizations are defined in:
utils/skills_config.json




