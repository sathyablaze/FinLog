# FinLog - Expenses Tracker 💰

A modern, responsive web application for tracking monthly expenses and managing your budget effectively with **3D design** and **dark/light mode** support.

![FinLog Banner](./images/banner.png)

## ✨ Features

### 🎨 **Modern Design**

- **3D UI Elements** with perspective transforms and hover effects
- **Dark/Light Mode Toggle** with green accent colors
- **Floating Action Button** for quick expense entry
- **Responsive Design** that works on all devices

![Light Mode](./images/light-mode.png) ![Dark Mode](./images/dark-mode.png)

### 💼 **Budget Management**

- **Monthly Budget Tracking** with separate views for each month
- **Real-time Balance Updates** as you add expenses
- **Salary Management** with add/edit functionality
- **Visual Dashboard** with yearly expense overview

![Months Management](./images/months-management.png)

### 📊 **Expense Tracking**

- **Quick Add Modal** accessible from anywhere with floating button
- **Category-based Organization** (Food, Dining, Entertainment, Travel, etc.)
- **Calendar View** showing daily expense totals
- **Interactive Charts** with monthly breakdowns

![Calendar View](./images/calendar-view.png)

### 🎯 **Smart Features**

- **Data Persistence** with JSON file storage
- **Theme Persistence** remembers your light/dark preference
- **Notification System** for user feedback
- **Clear All Data** option for fresh starts

## 🚀 Quick Start

### Prerequisites

- **Python** (version 3.8 or higher) - [Download here](https://www.python.org/downloads/)
- **pip** (Python package installer - comes with Python)

### Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/sathyablaze/FinLog.git
   cd FinLog
   ```

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:

   - **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows (Command Prompt)**:
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

5. **Start the application**:

   ```bash
   python app.py
   ```

6. **Open in browser**:
   - Navigate to `http://localhost:3000`
   - Start tracking your expenses! 🎉

## 📱 Screenshots

### Landing Page & Month Selection

![Months Management](./images/months-management.png)
_Select from 12 months with visual indicators for budgets and current month highlighting_

### Month at a Glance

![Month at a Glance](./images/month-glance.png)
_Complete overview of your monthly finances with balance summary and expense tracking_

### Calendar View

![Calendar View](./images/calendar-view.png)
_Daily expense tracking with visual calendar interface_

### Theme Support

![Light Mode](./images/light-mode.png)
_Clean and bright light theme_

![Dark Mode](./images/dark-mode.png)
_Elegant dark theme with green accents_

## 🎮 Usage Guide

### 1. **Select Your Year**

Use the arrow buttons to navigate between years and see your expense overview.

### 2. **Choose a Month**

Click on any month card to start managing that month's budget.

### 3. **Add Your Salary**

Enter your monthly income to establish your budget baseline.

### 4. **Track Expenses**

- **Quick Add**: Click the floating green button (💳) for instant expense entry
- **Detailed View**: Use the sidebar form for more control
- **Categories**: Organize expenses by type (Food, Travel, Entertainment, etc.)

### 5. **Monitor Your Budget**

- Watch real-time balance updates
- View daily totals in calendar format
- Analyze monthly trends with interactive charts

## 🛠️ Technical Stack

- **Backend**: Python + Flask
- **Storage**: JSON file-based data persistence
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Charts**: Chart.js for data visualization
- **Icons**: Font Awesome
- **Styling**: Modern CSS with 3D transforms and animations

## 📁 Project Structure

```
FinLog/
├── app.py                 # Flask server
├── requirements.txt       # Python dependencies
├── budget-data.json       # Data storage (auto-created)
├── public/
│   └── index.html         # Single-page application
├── images/                # Screenshots for README
└── README.md             # This file
```

## 🎨 Theme System

FinLog features a sophisticated theme system:

- **Light Mode**: Clean white backgrounds with green accents
- **Dark Mode**: Elegant dark surfaces with bright green highlights
- **Persistent**: Your theme choice is saved automatically
- **Adaptive**: Charts and UI elements adjust to your theme

## 🔧 Development

Run in development mode with auto-reload:

```bash
# Make sure virtual environment is activated
python app.py
```

The Flask development server will automatically reload when you make changes to the code.

## 🚀 Deployment

### Local Network Access

To access from other devices on your network:

```bash
python app.py
```

Then access via `http://YOUR_IP:3000`

### Cloud Deployment

This app is ready for deployment on:

- **Heroku**
- **PythonAnywhere**
- **Google Cloud Run**
- **DigitalOcean**
- **AWS Elastic Beanstalk**

For production deployment, consider using a WSGI server like **Gunicorn**:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:3000 app:app
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

MIT License - feel free to use and modify as needed.

## 🙏 Acknowledgments

- Chart.js for beautiful data visualization
- Font Awesome for crisp icons
- Modern CSS techniques for 3D effects

---

**Made with ❤️ by [Sathya Ram](https://github.com/sathyablaze)**

_If you found this project helpful, please give it a ⭐!_
