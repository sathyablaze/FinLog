from flask import Flask, jsonify, request, send_from_directory, g
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime
from pathlib import Path

app = Flask(__name__, static_folder='public', static_url_path='')
CORS(app)

# Database file path
DB_FILE = Path(__file__).parent / 'budget-data.db'

# Categories enum
CATEGORIES = [
    'FOOD',
    'DINING_OUT',
    'ENTERTAINMENT',
    'TRAVEL',
    'CASH_TRANSFER',
    'SALARY',
    'OTHER'
]


def get_db():
    """Get database connection"""
    if 'db' not in g:
        g.db = sqlite3.connect(str(DB_FILE))
        g.db.row_factory = sqlite3.Row  # Access columns by name
    return g.db


@app.teardown_appcontext
def close_db(error):
    """Close database connection"""
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    """Initialize database with tables"""
    with app.app_context():
        db = get_db()
        db.executescript('''
            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                year INTEGER NOT NULL,
                month INTEGER NOT NULL,
                initial_amount REAL NOT NULL,
                current_amount REAL NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE(year, month)
            );

            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                budget_id INTEGER NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (budget_id) REFERENCES budgets (id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_budget_year_month ON budgets(year, month);
            CREATE INDEX IF NOT EXISTS idx_expense_budget_id ON expenses(budget_id);
            CREATE INDEX IF NOT EXISTS idx_expense_date ON expenses(date);
        ''')
        db.commit()
        print('Database initialized successfully!')


def dict_from_row(row):
    """Convert sqlite3.Row to dictionary"""
    if row is None:
        return None
    return {key: row[key] for key in row.keys()}

# Routes


@app.route('/')
def index():
    """Serve main page"""
    return send_from_directory('public', 'index.html')


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get categories"""
    return jsonify(CATEGORIES)


@app.route('/api/budget', methods=['POST'])
def create_or_get_budget():
    """Create or get budget for a specific month"""
    data = request.get_json()
    year = data.get('year')
    month = data.get('month')
    initial_amount = data.get('initialAmount')

    if not year or not month or not initial_amount or initial_amount <= 0:
        return jsonify({'error': 'Invalid input data'}), 400

    db = get_db()

    # Try to get existing budget
    existing_budget = db.execute(
        'SELECT * FROM budgets WHERE year = ? AND month = ?',
        (year, month)
    ).fetchone()

    if existing_budget:
        return jsonify(dict_from_row(existing_budget))
    else:
        # Create new budget
        cursor = db.execute(
            '''INSERT INTO budgets (year, month, initial_amount, current_amount, created_at)
               VALUES (?, ?, ?, ?, ?)''',
            (year, month, initial_amount, initial_amount, datetime.now().isoformat())
        )
        db.commit()

        new_budget = db.execute(
            'SELECT * FROM budgets WHERE id = ?',
            (cursor.lastrowid,)
        ).fetchone()

        return jsonify(dict_from_row(new_budget))


@app.route('/api/budget/<int:budget_id>/expenses', methods=['GET'])
def get_expenses_for_budget(budget_id):
    """Get expenses for a budget"""
    db = get_db()
    expenses = db.execute(
        '''SELECT * FROM expenses 
           WHERE budget_id = ? 
           ORDER BY date DESC, created_at DESC''',
        (budget_id,)
    ).fetchall()

    return jsonify([dict_from_row(exp) for exp in expenses])


@app.route('/api/budget/<int:budget_id>/daily-summary', methods=['GET'])
def get_daily_summary(budget_id):
    """Get daily expense summary for a budget"""
    db = get_db()
    expenses = db.execute(
        'SELECT * FROM expenses WHERE budget_id = ?',
        (budget_id,)
    ).fetchall()

    # Group expenses by date and calculate totals
    daily_summary = {}
    for expense in expenses:
        exp_dict = dict_from_row(expense)
        date = exp_dict['date']

        if date not in daily_summary:
            daily_summary[date] = {
                'date': date,
                'total': 0,
                'count': 0,
                'expenses': []
            }

        daily_summary[date]['total'] += exp_dict['amount']
        daily_summary[date]['count'] += 1
        daily_summary[date]['expenses'].append(exp_dict)

    return jsonify(daily_summary)


@app.route('/api/budget/<int:year>/<int:month>', methods=['GET'])
def get_budget_by_year_month(year, month):
    """Get budget by year and month"""
    db = get_db()
    budget = db.execute(
        'SELECT * FROM budgets WHERE year = ? AND month = ?',
        (year, month)
    ).fetchone()

    if not budget:
        return jsonify({'error': 'Budget not found'}), 404

    return jsonify(dict_from_row(budget))


@app.route('/api/budget/<int:year>/<int:month>/salary', methods=['POST'])
def add_salary(year, month):
    """Add salary to budget"""
    data = request.get_json()
    salary = data.get('amount')

    if not salary or salary <= 0:
        return jsonify({'error': 'Invalid salary amount'}), 400

    db = get_db()

    # Check if budget exists
    budget = db.execute(
        'SELECT * FROM budgets WHERE year = ? AND month = ?',
        (year, month)
    ).fetchone()

    if budget:
        # Budget exists, add salary to it
        new_initial = budget['initial_amount'] + salary
        new_current = budget['current_amount'] + salary

        db.execute(
            '''UPDATE budgets 
               SET initial_amount = ?, current_amount = ?
               WHERE year = ? AND month = ?''',
            (new_initial, new_current, year, month)
        )
        db.commit()

        budget = db.execute(
            'SELECT * FROM budgets WHERE year = ? AND month = ?',
            (year, month)
        ).fetchone()
    else:
        # Budget doesn't exist, create new one with salary
        cursor = db.execute(
            '''INSERT INTO budgets (year, month, initial_amount, current_amount, created_at)
               VALUES (?, ?, ?, ?, ?)''',
            (year, month, salary, salary, datetime.now().isoformat())
        )
        db.commit()

        budget = db.execute(
            'SELECT * FROM budgets WHERE id = ?',
            (cursor.lastrowid,)
        ).fetchone()

    return jsonify(dict_from_row(budget))


@app.route('/api/budget/<int:year>/<int:month>/salary', methods=['PUT'])
def update_salary(year, month):
    """Update/Set salary for budget"""
    data = request.get_json()
    new_salary = data.get('amount')

    if not new_salary or new_salary <= 0:
        return jsonify({'error': 'Invalid salary amount'}), 400

    db = get_db()

    # Find existing budget
    budget = db.execute(
        'SELECT * FROM budgets WHERE year = ? AND month = ?',
        (year, month)
    ).fetchone()

    if not budget:
        return jsonify({'error': 'Budget not found'}), 404

    # Calculate the difference and update current amount accordingly
    difference = new_salary - budget['initial_amount']
    new_current = budget['current_amount'] + difference

    db.execute(
        '''UPDATE budgets 
           SET initial_amount = ?, current_amount = ?
           WHERE year = ? AND month = ?''',
        (new_salary, new_current, year, month)
    )
    db.commit()

    budget = db.execute(
        'SELECT * FROM budgets WHERE year = ? AND month = ?',
        (year, month)
    ).fetchone()

    return jsonify(dict_from_row(budget))


@app.route('/api/clear-all-data', methods=['DELETE'])
def clear_all_data():
    """Clear all data"""
    db = get_db()
    db.execute('DELETE FROM expenses')
    db.execute('DELETE FROM budgets')
    db.commit()

    return jsonify({'message': 'All data cleared successfully'})


@app.route('/api/budget/<int:year>/<int:month>/expense', methods=['POST'])
def add_expense(year, month):
    """Add expense"""
    data = request.get_json()
    description = data.get('description')
    amount = data.get('amount')
    category = data.get('category')
    date = data.get('date')

    if not description or not amount or amount <= 0 or not category or not date:
        return jsonify({'error': 'Invalid expense data'}), 400

    if category not in CATEGORIES:
        return jsonify({'error': 'Invalid category'}), 400

    db = get_db()

    # Get budget for the specified month
    budget = db.execute(
        'SELECT * FROM budgets WHERE year = ? AND month = ?',
        (year, month)
    ).fetchone()

    if not budget:
        return jsonify({'error': 'Budget not found for this month'}), 404

    # Add expense
    cursor = db.execute(
        '''INSERT INTO expenses (budget_id, description, amount, category, date, created_at)
           VALUES (?, ?, ?, ?, ?, ?)''',
        (budget['id'], description, amount,
         category, date, datetime.now().isoformat())
    )

    # Update budget current amount
    new_current = budget['current_amount'] - amount
    db.execute(
        'UPDATE budgets SET current_amount = ? WHERE id = ?',
        (new_current, budget['id'])
    )

    db.commit()

    print(f'Creating new expense with ID: {cursor.lastrowid}')

    new_expense = db.execute(
        'SELECT * FROM expenses WHERE id = ?',
        (cursor.lastrowid,)
    ).fetchone()

    print('Data saved successfully')
    return jsonify(dict_from_row(new_expense))


@app.route('/api/expenses/date/<string:date>', methods=['GET'])
def get_expenses_by_date(date):
    """Get expenses by date"""
    db = get_db()
    expenses = db.execute(
        'SELECT * FROM expenses WHERE date = ? ORDER BY created_at DESC',
        (date,)
    ).fetchall()

    return jsonify([dict_from_row(exp) for exp in expenses])


@app.route('/api/budgets', methods=['GET'])
def get_all_budgets():
    """Get all budgets"""
    db = get_db()
    budgets = db.execute(
        'SELECT * FROM budgets ORDER BY year DESC, month DESC'
    ).fetchall()

    return jsonify([dict_from_row(budget) for budget in budgets])


@app.route('/api/expense/<int:expense_id>', methods=['DELETE'])
def delete_expense(expense_id):
    """Delete expense"""
    db = get_db()

    # Find the expense
    expense = db.execute(
        'SELECT * FROM expenses WHERE id = ?',
        (expense_id,)
    ).fetchone()

    if not expense:
        return jsonify({'error': 'Expense not found'}), 404

    # Find the budget to update current amount
    budget = db.execute(
        'SELECT * FROM budgets WHERE id = ?',
        (expense['budget_id'],)
    ).fetchone()

    if not budget:
        return jsonify({'error': 'Budget not found'}), 404

    # Remove the expense
    db.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))

    # Update budget current amount (add back the expense amount)
    new_current = budget['current_amount'] + expense['amount']
    db.execute(
        'UPDATE budgets SET current_amount = ? WHERE id = ?',
        (new_current, budget['id'])
    )

    db.commit()

    return jsonify({'message': 'Expense deleted successfully'})


@app.errorhandler(Exception)
def handle_error(error):
    """Error handling middleware"""
    print(f'Error: {error}')
    import traceback
    traceback.print_exc()
    return jsonify({'error': 'Something went wrong!'}), 500


if __name__ == '__main__':
    # Initialize database on startup
    init_db()

    port = int(os.environ.get('PORT', 3000))
    print(f'Budget Tracker server is running on http://localhost:{port}')
    print(f'Database: {DB_FILE}')
    app.run(host='0.0.0.0', port=port, debug=True)
