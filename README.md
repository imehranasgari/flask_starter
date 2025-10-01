## RESTful API and Web Application Development with Flask

-----

### 1\. Project Title

**Flask Web Development and RESTful API Implementation**

-----

### 2\. Problem Statement and Goal of Project

The primary goal of this project is to demonstrate foundational skills in **Python web development** using the **Flask** framework. It showcases the ability to build both basic multi-page web applications for serving HTML content and a structured, functional **RESTful API** for data management.

-----

### 3\. Solution Approach

The project employs a modular approach with separate Python files to demonstrate different Flask capabilities:

1.  **Basic Web App (`app.py`):** Serves fundamental routes (home, index, about) by rendering static HTML templates.
2.  **Request Handling (`getpost.py`):** Illustrates handling different HTTP methods (**GET** and **POST**) to process user form data.
3.  **Jinja Templating (`jinja.py`):** Demonstrates advanced web application features, including:
      * Conditional rendering within templates (e.g., "pass" or "fail" based on a score).
      * Using request data from a **POST** form submission to calculate an average score.
      * Redirecting the user after a form submission (`redirect(url_for)` is implied by the code structure).
4.  **RESTful API (`api.py`):** Implements a standard CRUD (Create, Read, Update, Delete) API for managing a list of mock items using JSON payloads. This includes:
      * Retrieving all items (`GET /items`).
      * Retrieving a specific item (`GET /items/<id>`).
      * Creating a new item (`POST /items`).
      * Updating an item (`PUT`/`PATCH /items/<id>`).
      * Deleting an item (`DELETE /items/<id>`).

-----

### 4\. Technologies & Libraries

The project utilizes core tools for Python web and API development.

| Category | Technology | Files Used In |
| :--- | :--- | :--- |
| **Framework** | **Flask** (Web/API Framework) | `app.py`, `getpost.py`, `jinja.py`, `api.py` |
| **Data Handling** | `request` (Form and JSON data) | `getpost.py`, `jinja.py`, `api.py` |
| **API** | `jsonify` (JSON serialization) | `api.py` |
| **Web Rendering** | `render_template` (Jinja Templating) | `app.py`, `getpost.py`, `jinja.py` |
| **Utilities** | `url_for`, `redirect` (URL handling, implied) | `jinja.py` |
| **Environment** | `ipykernel`, `numpy`, `pandas`, `matplotlib`, `seaborn` | `requirements.txt` |

-----

### 5\. Description about Dataset

**Not provided.** The project does not utilize an external dataset.

  * The web application parts use simple user input (names, subject scores).
  * The RESTful API uses a small, in-memory list (`items`) to simulate a database for CRUD operations.

-----

### 6\. Installation & Execution Guide

This project requires Python 3.x and the dependencies listed in `requirements.txt`.

#### A. Installation

1.  **Clone the repository:**
    ```bash
    git clone [Your Repository URL]
    cd [Your Repository Name]
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

#### B. Execution

To run any of the Flask applications, execute the desired Python file from the terminal:

```bash
# Example: To run the RESTful API
python api.py
```

The application will typically start on `http://127.0.0.1:5000/` or `http://localhost:5000/`.

-----

### 7\. Key Results / Performance

This project focuses on functional implementation rather than performance metrics. Key results demonstrate competence in:

  * **API Design:** Successfully creating a fully functional, standard **REST API** with error handling (e.g., returning `404 Not Found` for missing items and `400 Bad Request` for invalid payloads).
  * **Form Handling:** Ability to process form submissions using the **POST** method and extract data from the `request.form` object.
  * **Dynamic Content Generation:** Utilizing **Jinja templating** to pass variables, dictionaries, and apply conditional logic (e.g., calculating an average score and assigning a "pass" or "fail" result dynamically).

-----

### 8\. Screenshots / Sample Output

**Not provided** (requires HTML/browser-rendered output).

However, an example of the output for the **Jinja Templating** logic demonstrates the calculation capability:

| Input Score | URL Route | Expected Output | Logic Implemented In |
| :--- | :--- | :--- | :--- |
| **85** | `/sucsess/85` | `resualt.html` rendered with `resualt='pass'` | `jinja.py` (`sucsess` function) |
| **40** | `/sucsess/40` | `resualt.html` rendered with `resualt='fail'` | `jinja.py` (`sucsess` function) |

-----

### 9\. Additional Learnings / Reflections

This project served as an excellent exercise in segmenting a larger Flask application into dedicated functions. Specifically, it highlighted:

  * **Best Practices for APIs:** Implementing proper HTTP status codes (`201` for creation, `404` for not found, etc.) and handling JSON data using `jsonify` and `request.json` is critical for building robust services.
  * **Code Reusability in Flask:** The patterns used in `getpost.py` and `jinja.py` demonstrate how to accept form data and handle control flow (like calculation and redirection) in a clean, maintainable way. The separation of logic (score calculation in the Python view) from presentation (rendering in the Jinja template) is a key takeaway.

-----

## 👤 Author

## Mehran Asgari

## **Email:** [imehranasgari@gmail.com](mailto:imehranasgari@gmail.com).

## **GitHub:** [https://github.com/imehranasgari](https://github.com/imehranasgari).

-----

## 📄 License

This project is licensed under the Apache 2.0 License – see the `LICENSE` file for details.

> 💡 *Some interactive outputs (e.g., plots, widgets) may not display correctly on GitHub. If so, please view this notebook via [nbviewer.org](https://nbviewer.org) for full rendering.*