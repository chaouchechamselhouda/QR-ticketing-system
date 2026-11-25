
## Installation

### 1. Clone the project

```bash
git clone YOUR_REPOSITORY_URL
cd backend
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```powershell
.\venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run migrations

```bash
cd booking_service
python manage.py migrate
```

### 6. Start the server

```bash
python manage.py runserver
```

API available at:

`http://127.0.0.1:8000/`
