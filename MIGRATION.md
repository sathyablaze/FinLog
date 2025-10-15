# Migration Guide: Node.js to Python Flask

## What Changed?

This project has been migrated from **Node.js/Express** to **Python/Flask**. All functionality remains the same - only the backend technology has changed.

## Changes Summary

### Files Added

- ✅ `app.py` - Flask server (replaces `server.js`)
- ✅ `requirements.txt` - Python dependencies (replaces `package.json` for backend)
- ✅ `start.bat` - Windows startup script
- ✅ `start.sh` - Linux/macOS startup script

### Files Modified

- 📝 `README.md` - Updated with Python setup instructions
- 📝 `.gitignore` - Added Python-specific entries

### Files Removed (Optional)

- ❌ `server.js` - No longer needed (kept for reference)
- ❌ `node_modules/` - Can be deleted
- ❌ `package-lock.json` - Can be deleted

## Quick Start

### Option 1: Using Start Script (Recommended)

**Windows:**

```cmd
start.bat
```

**Linux/macOS:**

```bash
chmod +x start.sh
./start.sh
```

### Option 2: Manual Setup

1. **Create virtual environment:**

   ```bash
   python -m venv .venv
   ```

2. **Activate virtual environment:**

   - Windows (PowerShell): `.\.venv\Scripts\Activate.ps1`
   - Windows (CMD): `.venv\Scripts\activate.bat`
   - Linux/macOS: `source .venv/bin/activate`

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the server:**

   ```bash
   python app.py
   ```

5. **Access the application:**
   - Open browser: `http://localhost:3000`

## API Compatibility

All API endpoints remain **100% compatible**. No frontend changes required!

| Endpoint                              | Method   | Status     |
| ------------------------------------- | -------- | ---------- |
| `/api/categories`                     | GET      | ✅ Working |
| `/api/budget`                         | POST     | ✅ Working |
| `/api/budget/:year/:month`            | GET      | ✅ Working |
| `/api/budget/:year/:month/salary`     | POST/PUT | ✅ Working |
| `/api/budget/:year/:month/expense`    | POST     | ✅ Working |
| `/api/budget/:budgetId/expenses`      | GET      | ✅ Working |
| `/api/budget/:budgetId/daily-summary` | GET      | ✅ Working |
| `/api/budgets`                        | GET      | ✅ Working |
| `/api/expense/:expenseId`             | DELETE   | ✅ Working |
| `/api/clear-all-data`                 | DELETE   | ✅ Working |

## Data Migration

Your existing `budget-data.json` file works **without any changes**! The Flask backend uses the same JSON structure.

## Dependencies Comparison

### Before (Node.js)

```json
{
  "express": "^4.18.2",
  "cors": "^2.8.5",
  "body-parser": "^1.20.2",
  "fs-extra": "^11.1.1"
}
```

### After (Python)

```
Flask==3.0.0
Flask-CORS==4.0.0
Werkzeug==3.0.1
```

## Why Flask?

✅ **Simpler syntax** - Python is more readable  
✅ **Same functionality** - All features preserved  
✅ **Easy deployment** - Many Python hosting options  
✅ **Better integration** - With data science tools if needed  
✅ **Active ecosystem** - Large Python community

## Troubleshooting

### Issue: Virtual environment not activating

**Solution:** Make sure Python is installed and in your PATH.

### Issue: "Flask" module not found

**Solution:** Activate virtual environment first, then install dependencies.

### Issue: Port 3000 already in use

**Solution:** Stop other services or change port in `app.py`:

```python
port = int(os.environ.get('PORT', 3000))  # Change 3000 to another port
```

### Issue: CORS errors in browser

**Solution:** Already handled! Flask-CORS is configured for all origins.

## Performance

Flask performance is comparable to Express for this use case:

- ⚡ Fast response times
- 💾 Same JSON file storage
- 🔄 Efficient request handling

## Production Deployment

For production, use **Gunicorn** (WSGI server):

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:3000 app:app
```

Or create a `Procfile` for Heroku:

```
web: gunicorn app:app
```

## Need Help?

- Check the updated `README.md` for detailed instructions
- Review `app.py` for Flask implementation details
- All frontend code in `public/index.html` remains unchanged

---

**Migration Complete! Your budget tracker now runs on Python Flask! 🎉**
