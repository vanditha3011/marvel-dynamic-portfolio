# Dynamic Personal Portfolio & Admin Dashboard

A full-stack personal portfolio web application with an integrated administrative dashboard built for **UVCE MARVEL R&D Lab (Level 0 — Task 2)**. It allows the portfolio owner to dynamically add, view, update, and delete profile details, skills, projects, and achievements through a browser interface without modifying source code.

## Live Application Links
- **Public Portfolio:** https://marvel-dynamic-portfolio.onrender.com/
- **Admin Dashboard:** https://marvel-dynamic-portfolio.onrender.com/admin


---

## System Architecture

```mermaid
flowchart LR
    A["Public Portfolio<br/>(templates/index.html)"] <-->|"GET /api/portfolio<br/>(JSON)"| C["Python Flask Server<br/>(app.py)"]
    B["Admin Dashboard<br/>(templates/admin.html)"] <-->|"GET / POST / PUT / DELETE<br/>(JSON)"| C
    C <-->|"Read / Write"| D[("In-Memory Data Store<br/>(port_data dict)")]
```


- **Frontend (`templates/index.html`, `templates/admin.html`):** Responsive HTML5, CSS3 (Grid/Flexbox), and Vanilla JavaScript using the Fetch API (`async/await`) to render data dynamically and perform asynchronous CRUD updates without page reloads.
- **Backend (`app.py`):** Lightweight Python Flask server serving HTML views and RESTful JSON endpoints with input validation and standard HTTP status codes (`200`, `201`, `400`, `404`).
- **Data Management:** Shared in-memory Python dictionary (`port_data`) accessed consistently by both the public portfolio and admin dashboard.

---

## Tech Stack
- **Backend:** Python 3, Flask, Gunicorn
- **Frontend:** HTML5, CSS3, JavaScript (ES6+ Fetch API)
- **Deployment & Version Control:** GitHub, Render

---

## Project Structure

```text
marvel-dynamic-portfolio/
├── app.py                # Flask application, page routes, and REST API endpoints
├── requirements.txt      # Python dependencies (flask, gunicorn)
├── README.md             # Project architecture, API docs, and setup guide
└── templates/
    ├── index.html        # Public portfolio webpage (/)
    └── admin.html        # Administrative dashboard webpage (/admin)
```

---

## REST API Endpoints

### Portfolio & Profile

| Method | Endpoint | Description | Request Body (JSON) | Status Codes |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/portfolio` | Retrieve full portfolio data (profile, skills, projects, achievements) | None | `200 OK` |
| `PUT` | `/api/profile` | Update name, college/title, and bio | `{"name": "...", "college": "...", "bio": "..."}` | `200 OK`, `400 Bad Request` |

### Skills Management

| Method | Endpoint | Description | Request Body (JSON) | Status Codes |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/skills` | Add a new skill | `{"name": "Python", "level": "Beginner"}` | `201 Created`, `400 Bad Request` |
| `PUT` | `/api/skills/<id>` | Update an existing skill by ID | `{"name": "Python", "level": "Intermediate"}` | `200 OK`, `400`, `404 Not Found` |
| `DELETE` | `/api/skills/<id>` | Delete a skill by ID | None | `200 OK`, `404 Not Found` |

### Projects Management

| Method | Endpoint | Description | Request Body (JSON) | Status Codes |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/projects` | Add a new project | `{"title": "...", "description": "...", "tech": "..."}` | `201 Created`, `400 Bad Request` |
| `PUT` | `/api/projects/<id>` | Update an existing project by ID | `{"title": "...", "description": "...", "tech": "..."}` | `200 OK`, `400`, `404 Not Found` |
| `DELETE` | `/api/projects/<id>` | Delete a project by ID | None | `200 OK`, `404 Not Found` |

### Achievements Management

| Method | Endpoint | Description | Request Body (JSON) | Status Codes |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/achievements` | Add a new achievement | `{"title": "..."}` | `201 Created`, `400 Bad Request` |
| `DELETE` | `/api/achievements/<id>` | Delete an achievement by ID | None | `200 OK`, `404 Not Found` |

---

## Local Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd marvel-dynamic-portfolio
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the development server:**
   ```bash
   python app.py
   ```
4. **Access the application:**
   - Public Portfolio: `http://127.0.0`
   - Admin Dashboard: `http://127.0.0`

---

## Known Limitations
- **In-Memory Data Persistence:** Data is stored in server RAM (`port_data`). If the server restarts or spins down due to inactivity on free cloud hosting, runtime changes reset to the default values defined in `app.py`.
- **Single-User Demonstration Mode:** The `/admin` route is publicly accessible without session authentication for ease of evaluation.
---

## Screenshots & Dynamic Update Proof

### 1. Public Portfolio (Initial State)
<img width="1000" height="962" alt="download" src="https://github.com/user-attachments/assets/8491416b-8318-460c-95a5-67a0396ebd23" />


### 2. Admin Dashboard (Content Management)
<img width="867" height="1000" alt="download" src="https://github.com/user-attachments/assets/239276b1-305e-46c8-ad21-b406e59a24dc" />


### 3. Public Portfolio (After Dynamic Update)
<img width="938" height="1000" alt="download" src="https://github.com/user-attachments/assets/69251873-46da-4299-80db-d9c165fe4eff" />

