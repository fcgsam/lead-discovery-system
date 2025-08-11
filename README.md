
# 🚀 Lead Discovery System

A **Django-based backend system** integrated with **Hunter.io API** for discovering decision-makers at companies, with **n8n workflow automation**.  
Includes AI-powered email generation using **Mistral AI**.

---

## 📑 Table of Contents
1. [Features](#features)
2. [Tech Stack](#tech-stack)
3. [Quick Start](#quick-start)
4. [Running the Application](#running-the-application)
5. [n8n Workflow Setup](#n8n-workflow-setup)
6. [API Endpoints](#api-endpoints)
7. [Usage](#usage)
8. [Database Schema](#database-schema)
9. [Troubleshooting](#troubleshooting)
10. [Screenshots](#screenshots-optional)
11. [Demo Video](#demo-video-optional)

---

## Features

- 🔐 **User Authentication** (Login/Logout)
- 🏢 **Company Management** (Add / View companies)
- 📧 **Contact Discovery** via **Hunter.io API**
- ⚙️ **n8n Workflow Automation** (Manual Trigger)
- ✍️ **AI Email Generation** using **Mistral AI**
- 📄 Paginated & Searchable Contact Lists
- 📱 Responsive Tailwind CSS UI

---

## Tech Stack

| Component         | Technology |
|-------------------|------------|
| **Backend**       | Django 4.x |
| **Database**      | SQLite (default) |
| **APIs**          | Hunter.io, Mistral AI |
| **Automation**    | n8n |
| **Frontend**      | HTML, CSS, Tailwind CSS |

---

##  Quick Start

### 1️⃣ Clone the repository
```bash
git clone https://github.com/fcgsam/lead-discovery-system.git
cd lead-discovery-system
````

### 2️⃣ Set up Python environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3️⃣ Configure environment variables

Create a `.env` file in the root:

```ini
SECRET_KEY=your_django_secret_key
DEBUG=True

# API Keys
MISTRAL_API_KEY=your_mistral_api_key

# Email Settings (if using email sending)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
EMAIL_USE_TLS=True
```

### 4️⃣ Run database migrations

```bash
python manage.py migrate
```

### 5️⃣ Create superuser

```bash
python manage.py createsuperuser
```

---

## Running the Application

### Start Django Server

```bash
python manage.py runserver
```

Access at **[http://localhost:8000](http://localhost:8000)**

### Start n8n (in another terminal)

```bash
n8n start
```

Access at **[http://localhost:5678](http://localhost:5678)**

---

## n8n Workflow Setup

1. Open n8n dashboard
2. **Import** the provided `My workflow.json`
3. Configure **Hunter.io API key** in workflow
4. Update API URLs to match your Django server:

   * `GET /api/companies` (fetch company data)
   * `POST /api/webhooks/n8n-leads` (send enriched contacts back)

---

## API Endpoints

| Endpoint                      | Method | Description                    |
| ----------------------------- | ------ | ------------------------------ |
| `/api/companies`              | GET    | List all companies             |
| `/api/companies`              | POST   | Add a new company              |
| `/api/discover/<company_id>/` | GET    | Get contacts for a company     |
| `/api/webhooks/n8n-leads`     | POST   | Receive enriched data from n8n |
| `/api/contacts`               | GET    | List all contacts              |

---

## Usage

1. **Login** → [http://localhost:8000/login](http://localhost:8000/login) (use superuser credentials)
2. **Add a company** → Fill in Name, Website, Funding Stage
3. **Run Lead Discovery** → In n8n, click **Execute Workflow**
4. **View contacts** → Contacts appear in your dashboard
5. **Send AI Emails** → Generate & send via integrated Mistral AI

---

## Database Schema

```python
class Company(models.Model):
    name = models.CharField(max_length=255)
    website = models.URLField()
    funding_stage = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

class Contact(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    email = models.EmailField()
    linkedin_url = models.URLField(blank=True, null=True)
```

---

## Troubleshooting

**1. n8n workflow fails**

* Check API keys in `.env`
* Verify Django server is running
* View n8n execution logs

**2. No contacts found**

* Ensure company website is valid
* Check Hunter.io API quota

**3. Email sending fails**

* Set up SMTP settings in `.env` & `settings.py`
* Use **App Password** (not regular email password)


---



## Screenshots 

### Login Page
![alt text](login_page.png)

### Dashboard
![alt text](dashboard.png)

### Add Company Page
![alt text](add_company.png)


### Company List
![alt text](company_list.png)

---

## 🎥 Demo Video 
<video controls src="20250811-1238-05.2477192.mp4" title="Title"></video>


