# Temperature Converter

A simple Django web application that converts temperature from Celsius to Fahrenheit using AJAX for seamless user experience.

## Features

- ✨ Convert temperature from Celsius to Fahrenheit
- 🔄 Real-time conversion using AJAX
- 🎨 Responsive and user-friendly interface
- 🛡️ CSRF protection enabled
- 📱 Mobile-friendly design

## Project Structure

```
tempConvert/
├── tempConvert/              # Django project configuration
│   ├── settings.py          # Project settings
│   ├── urls.py              # URL routing
│   ├── views.py             # Application views
│   ├── asgi.py              # ASGI configuration
│   ├── wsgi.py              # WSGI configuration
│   └── __init__.py
├── templates/
│   └── converter.html       # Main template
├── static/
│   ├── style.css            # Stylesheet
│   └── ajax_script.js       # AJAX functionality
├── manage.py                # Django management script
├── db.sqlite3               # SQLite database
└── README.md                # This file
```

## Prerequisites

- Python 3.8+
- pip (Python package installer)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/tempConvert.git
   cd tempConvert
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install required dependencies**
   ```bash
   pip install django
   ```

5. **Run migrations** (if needed)
   ```bash
   python manage.py migrate
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open your browser and navigate to: `http://127.0.0.1:8000/`

## Usage

1. Enter a temperature value in Celsius
2. Click the "Convert Temp." button
3. The result in Fahrenheit will be displayed below

## Technologies Used

- **Backend**: Django (Python web framework)
- **Frontend**: HTML, CSS, JavaScript
- **AJAX**: jQuery for asynchronous requests
- **Database**: SQLite

## API Endpoints

- **GET** `/` - Display the converter page
- **POST** `/convert_temp/` - Convert temperature (AJAX endpoint)
  - Request: `num` (temperature in Celsius)
  - Response: `{ "result": <fahrenheit>, "num": <celsius> }`

## Development

### Running Tests
```bash
python manage.py test
```

### Creating a Superuser (Admin)
```bash
python manage.py createsuperuser
```

### Accessing Admin Panel
```bash
python manage.py runserver
# Navigate to http://127.0.0.1:8000/admin/
```

## Security Notes

⚠️ **Important**: Before deploying to production:
- Set `DEBUG = False` in `settings.py`
- Generate a new `SECRET_KEY`
- Add your domain to `ALLOWED_HOSTS`
- Use environment variables for sensitive data
- Configure a production database (PostgreSQL recommended)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

Rishikesh

## Support

If you encounter any issues or have questions, please open an issue in the repository.

---

**Happy Temperature Converting! 🌡️**
