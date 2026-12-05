# Enhanced MapQuest Route Analyzer with Webex Notifications

## Project Overview

The Enhanced MapQuest Route Analyzer is a Python-based application that retrieves routing information through the MapQuest Directions API. It allows users to enter their origin and destination, select their preferred unit of measurement, and view route details through a formatted command-line interface.

The application also integrates the Webex API to send automated trip summaries to a designated Webex space. GitHub is used for collaborative development and version control, while Jenkins automates unit testing and build verification.

## Features

- Route retrieval through the MapQuest Directions API
- Origin and destination input validation
- Kilometers and miles selection
- Formatted route information using Rich
- Distance, travel time, and turn-by-turn directions
- Automated Webex trip notifications
- API error and exception handling
- Automated unit testing
- Jenkins pipeline integration

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| MapQuest Directions API | Route retrieval |
| Webex REST API | Trip notifications |
| Rich | Command-line interface |
| Requests | HTTP requests |
| Python-dotenv | Environment variable management |
| Unittest | Automated unit testing |
| Git and GitHub | Version control and collaboration |
| Jenkins | Continuous integration and build verification |

## Project Structure

```text
mapquest-route-analyzer/
├── main.py
├── mapquest_api.py
├── ui.py
├── webex_api.py
├── tests/
│   ├── test_setup.py
│   ├── test_mapquest.py
│   ├── test_webex.py
│   ├── test_ui.py
│   └── test_main.py
├── Jenkinsfile
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Configuration

### 1. Clone the repository
git clone (https://github.com/mkdcvl/mapquest-route-analyzer.git)
cd mapquest-route-analyzer

### 2. Create a virtual environment

python -m venv .venv

Activate the virtual environment on Windows:

.venv\Scripts\Activate.ps1

### 3. Install the dependencies

pip install -r requirements.txt

### 4. Configure environment variables

Create a `.env` file in the project root directory containing the following:


MAPQUEST_API_KEY=your_mapquest_api_key
WEBEX_BOT_TOKEN=your_webex_bot_token
WEBEX_ROOM_ID=your_webex_room_id


The `.env` file must not be committed to the repository to protect sensitive credentials.

## Running the Application


python main.py


Enter the origin, destination, and preferred unit of measurement when prompted. The application retrieves and displays route information and sends a trip summary to the configured Webex space.

## System Architecture

The application follows a modular architecture consisting of four primary components:

- `main.py` — Coordinates the application workflow.
- `mapquest_api.py` — Handles route retrieval and MapQuest API responses.
- `ui.py` — Handles user input, route presentation, and error messages.
- `webex_api.py` — Formats and sends trip summaries to Webex.

## Version Control and Collaboration

The team used Git and GitHub to manage parallel development. Individual feature branches were created for application components and automated tests.

Pull requests were used to consolidate changes into the main branch. Merge conflicts were resolved to maintain compatibility between application modules.

## Automated Unit Testing

Run the complete unit test suite using:

python -m unittest discover -s tests -v


### Final Test Results

| Test Category | Total Tests | Passed | Failed |
|---|---:|---:|---:|
| MapQuest API | 15 | 15 | 0 |
| Webex API | 17 | 17 | 0 |
| User Interface | 18 | 18 | 0 |
| Application Flow | 9 | 9 | 0 |
| Environment Setup | 3 | 3 | 0 |
| **Total** | **62** | **62** | **0** |

**Overall Test Pass Rate: 100%**

Mocked API responses were used to verify successful requests and error-handling scenarios, including invalid credentials, connection errors, missing environment variables, request timeouts, and server errors.

## Jenkins Pipeline

Jenkins automates the execution of unit tests and build verification using the Jenkinsfile included in the repository.

The final pipeline successfully executed all 62 unit tests.

- Tests executed: 62
- Tests passed: 62
- Tests failed: 0
- Test execution time: 0.089 seconds
- Build status: SUCCESS

## Team Contributions

| Member | Responsibilities |
|---|---|
| Neri | MapQuest API and backend development |
| Bea | User interface development and Scrum documentation |
| Maxine | Webex API integration and notification functionality |
| Julia | Scrum leadership, quality assurance, automated unit testing, application integration, and Jenkins pipeline configuration |

## Recommendations

Future improvements may include a graphical user interface, additional route preferences, enhanced notification formatting, and expanded integration testing.

## Project Status

The core application has been implemented and successfully verified through local unit testing, Jenkins automated testing, and end-to-end application testing.