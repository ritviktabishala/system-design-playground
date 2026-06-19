# System Design Playground

An interactive web application for designing system architectures, visualizing component relationships as graphs, and automatically analyzing designs for common scalability and reliability issues.

---

## Features

### Architecture Management

* Create, view, and manage multiple system architectures.
* Store architecture metadata and summaries.

### Component Management

* Add, edit, and delete architecture components.
* Supported component types:

  * Load Balancer
  * API Server
  * Database
  * Cache
  * Message Queue
  * CDN
  * Storage Service

### Connection Management

* Create directed connections between components.
* Model system data flow visually.

### Interactive Graph Visualization

* Real-time architecture visualization using Cytoscape.js.
* Node selection and component inspection.
* Persistent node positions.

### Automated Architecture Analysis

Detects common system design issues such as:

* Missing Load Balancer
* Missing Cache Layer
* Single Database Point of Failure
* Missing Message Queue

### Templates

Quick-start architecture templates:

* URL Shortener
* Chat Application
* E-Commerce Platform

### Import / Export

* Export architectures as JSON.
* Import architectures from JSON.
* Share and restore system designs easily.

---

## Screenshots

### Dashboard

Add screenshot here.

### Graph Visualization

Add screenshot here.

### Analysis Panel

Add screenshot here.

---

## Tech Stack

### Backend

* FastAPI
* SQLAlchemy
* SQLite
* Pydantic

### Frontend

* HTML
* CSS
* JavaScript
* Cytoscape.js

---

## Project Architecture

Architectures are represented as directed graphs.

* Components → Nodes
* Connections → Edges

The backend stores architecture metadata and graph relationships, while the analysis engine evaluates designs against predefined system-design rules.

---

## Current Analysis Rules

| Rule                  | Severity |
| --------------------- | -------- |
| Missing Load Balancer | High     |
| Missing Cache Layer   | Medium   |
| Single Database SPOF  | High     |
| Missing Message Queue | Medium   |

---

## Running Locally

### Clone Repository

```bash
git clone https://github.com/ritviktabishala/system-design-playground.git

cd system-design-playground
```

### Backend Setup

```bash
pip install -r requirements.txt

uvicorn main:app --reload
```

Backend runs on:

```text
http://localhost:8000
```

### Frontend

Open:

```text
Frontend/index.html
```

or run:

```bash
cd Frontend

python -m http.server 5500
```

---

## Future Improvements

* Drag-and-drop component creation
* Visual connection creation
* Additional architecture analysis rules
* Architecture health scoring
* Deployment support
* Multi-user collaboration

---

## Author

Ritvik Rohan Reddy

Built as a backend-focused project to explore system design concepts, graph modeling, architecture analysis, and full-stack application development.
