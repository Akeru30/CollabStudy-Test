# CollabStudy - AI-Enhanced Learning Hub

A modern web application for collaborative learning with AI-powered features, built with Flask, SQLite, and modern web technologies.

## 🚀 Features

- **User Authentication**: Secure registration and login system
- **Study Groups**: Create and join study groups with real-time chat
- **AI-Powered Matching**: Intelligent group matching based on study interests
- **Real-Time Collaboration**: Live chat and file sharing capabilities
- **Responsive Design**: Mobile-first design that works on all devices
- **Database Backend**: SQLite database with Flask API

## 🛠️ Technology Stack

### Backend
- **Flask**: Python web framework
- **SQLAlchemy**: Database ORM
- **SQLite**: Lightweight database
- **Werkzeug**: Security utilities

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with animations
- **JavaScript**: Interactive functionality
- **Tailwind CSS**: Utility-first CSS framework
- **Font Awesome**: Icon library

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)
- Modern web browser

## 🚀 Installation & Setup

### 1. Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd Test

# Or simply download and extract the files to a folder
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## 🗄️ Database Structure

### Tables
- **users**: User accounts and profiles
- **study_groups**: Study group information
- **study_group_members**: Group membership and roles
- **messages**: Chat messages within groups
- **study_sessions**: Scheduled study sessions

### Sample Data
The application automatically creates:
- Admin user (username: `admin`, password: `admin123`)
- Sample Computer Science study group
- Sample chat messages

## 🔐 API Endpoints

### Authentication
- `POST /api/register` - User registration
- `POST /api/login` - User login
- `GET /api/logout` - User logout

### Study Groups
- `GET /api/groups` - List public study groups
- `POST /api/groups` - Create new study group
- `POST /api/groups/<id>/join` - Join a study group

### Messaging
- `GET /api/groups/<id>/messages` - Get group messages
- `POST /api/groups/<id>/messages` - Send message to group

### Users
- `GET /api/users/online` - Get online users
- `GET /api/users/<id>/profile` - Get user profile

## 🎯 Usage

### 1. Registration
- Click "Sign Up" button
- Fill in your details (username, full name, email, password, study interests)
- Submit the form

### 2. Login
- Use your registered email and password
- Access your personalized dashboard

### 3. Study Groups
- Browse available study groups
- Join groups that match your interests
- Participate in group discussions

### 4. Chat
- Send messages in your study groups
- Receive AI-powered responses
- Share resources and collaborate

## 🔧 Customization

### Adding New Features
1. Update the database models in `app.py`
2. Add new API endpoints
3. Update the frontend JavaScript
4. Modify the HTML/CSS as needed

### Styling
- Modify `styles.css` for custom styling
- Update Tailwind classes in HTML for layout changes
- Add new animations and transitions

### Database
- Modify models in `app.py`
- Run `db.create_all()` to update schema
- Add sample data as needed

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Change port in app.py
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **Database errors**
   ```bash
   # Delete collabstudy.db and restart
   rm collabstudy.db
   python app.py
   ```

3. **Module not found errors**
   ```bash
   # Reinstall requirements
   pip install -r requirements.txt
   ```

### Debug Mode
The application runs in debug mode by default. Check the console for detailed error messages.

## 📱 Browser Compatibility

- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## 🔒 Security Features

- Password hashing with Werkzeug
- Session management
- Input validation
- SQL injection protection via SQLAlchemy

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production
```bash
# Use a production WSGI server like Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Environment Variables
- `SECRET_KEY`: Change the secret key in production
- `DATABASE_URL`: Use environment variable for database connection

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For support and questions:
- Check the troubleshooting section
- Review the API documentation
- Open an issue on the repository

---

**Happy Learning! 🎓✨**
