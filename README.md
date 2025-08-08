# Events Site

A modern, responsive Django web application for managing and displaying events. Built with Django 5.2.4 and Bootstrap 5.

## 🌟 Features

- **Modern UI/UX**: Beautiful, responsive design with Bootstrap 5
- **Event Management**: Add, edit, and delete events through Django admin
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Admin Interface**: Powerful Django admin panel for event management
- **Sample Data**: Pre-loaded with sample events to get you started

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/event-site.git
   cd event-site
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Run migrations**
   ```bash
   python3 manage.py migrate
   ```

5. **Create a superuser (optional)**
   ```bash
   python3 manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python3 manage.py runserver
   ```

7. **Open your browser**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
eventsite/
├── events/                 # Main events app
│   ├── admin.py           # Admin configuration
│   ├── models.py          # Event model
│   ├── views.py           # View functions
│   ├── urls.py            # URL routing
│   └── templates/         # HTML templates
│       └── events/
│           └── home.html  # Main homepage
├── eventsite/             # Project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── manage.py              # Django management script
└── README.md              # This file
```

## 🎯 Features in Detail

### Event Model
- **Name**: Event title
- **Date**: Event date
- **Location**: Event venue
- **Description**: Detailed event information

### Admin Interface
- List view with all event details
- Filtering by date and location
- Search functionality
- Date hierarchy navigation

### Frontend Features
- Hero section with call-to-action
- Event cards with hover effects
- About and contact sections
- Responsive navigation
- Modern gradient design

## 🛠️ Customization

### Adding New Events
1. Go to http://127.0.0.1:8000/admin/
2. Login with your superuser credentials
3. Click on "Events" under the "Events" section
4. Click "Add Event" and fill in the details
5. Save the event

### Styling Customization
- Edit `events/templates/events/home.html` to modify the design
- The template uses Bootstrap 5 classes for styling
- Custom CSS is included in the `<style>` section

## 🔧 Development

### Running Tests
```bash
python3 manage.py test
```

### Creating New Migrations
```bash
python3 manage.py makemigrations
```

### Applying Migrations
```bash
python3 manage.py migrate
```

## 📱 Responsive Design

The site is fully responsive and includes:
- Mobile-first design approach
- Bootstrap 5 grid system
- Flexible navigation menu
- Optimized images and layouts

## 🎨 Technologies Used

- **Backend**: Django 5.2.4
- **Frontend**: HTML5, CSS3, JavaScript
- **CSS Framework**: Bootstrap 5.3.0
- **Icons**: Font Awesome 6.0.0
- **Database**: SQLite (development)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Team
- Font Awesome
- The Django Community

---

⭐ If you found this project helpful, please give it a star!
