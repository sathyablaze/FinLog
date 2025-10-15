const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const path = require('path');
const fs = require('fs-extra');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(bodyParser.json());
app.use(express.static('public'));

// Database file path
const DB_FILE = path.join(__dirname, 'budget-data.json');

// Initialize database
let db = {
    budgets: [],
    expenses: [],
    nextBudgetId: 1,
    nextExpenseId: 1
};

// Load data from file
function loadData() {
    try {
        if (fs.existsSync(DB_FILE)) {
            db = fs.readJsonSync(DB_FILE);
        }
    } catch (error) {
        console.error('Error loading data:', error);
    }
}

// Save data to file
function saveData() {
    try {
        fs.writeJsonSync(DB_FILE, db, { spaces: 2 });
    } catch (error) {
        console.error('Error saving data:', error);
    }
}

// Initialize data
loadData();

// Categories enum
const CATEGORIES = [
    'FOOD',
    'DINING_OUT',
    'ENTERTAINMENT',
    'TRAVEL',
    'CASH_TRANSFER',
    'SALARY',
    'OTHER'
];

// Routes

// Serve main page
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Get categories
app.get('/api/categories', (req, res) => {
    res.json(CATEGORIES);
});

// Create or get budget for a specific month
app.post('/api/budget', (req, res) => {
    const { year, month, initialAmount } = req.body;

    if (!year || !month || !initialAmount || initialAmount <= 0) {
        return res.status(400).json({ error: 'Invalid input data' });
    }

    // First, try to get existing budget
    const existingBudget = db.budgets.find(b => b.year === year && b.month === month);

    if (existingBudget) {
        return res.json(existingBudget);
    } else {
        // Create new budget
        const newBudget = {
            id: db.nextBudgetId++,
            year: year,
            month: month,
            initial_amount: initialAmount,
            current_amount: initialAmount,
            created_at: new Date().toISOString()
        };

        db.budgets.push(newBudget);
        saveData();
        res.json(newBudget);
    }
});

// Get expenses for a budget (MUST come before /api/budget/:year/:month)
app.get('/api/budget/:budgetId/expenses', (req, res) => {
    const budgetId = parseInt(req.params.budgetId);

    const expenses = db.expenses
        .filter(e => e.budget_id === budgetId)
        .sort((a, b) => new Date(b.date) - new Date(a.date) || new Date(b.created_at) - new Date(a.created_at));

    res.json(expenses);
});

// Get daily expense summary for a budget (MUST come before /api/budget/:year/:month)
app.get('/api/budget/:budgetId/daily-summary', (req, res) => {
    const budgetId = parseInt(req.params.budgetId);

    const expenses = db.expenses.filter(e => e.budget_id === budgetId);
    
    // Group expenses by date and calculate totals
    const dailySummary = {};
    expenses.forEach(expense => {
        const date = expense.date;
        if (!dailySummary[date]) {
            dailySummary[date] = {
                date: date,
                total: 0,
                count: 0,
                expenses: []
            };
        }
        dailySummary[date].total += expense.amount;
        dailySummary[date].count += 1;
        dailySummary[date].expenses.push(expense);
    });

    res.json(dailySummary);
});

// Get budget by year and month
app.get('/api/budget/:year/:month', (req, res) => {
    const year = parseInt(req.params.year);
    const month = parseInt(req.params.month);

    const budget = db.budgets.find(b => b.year === year && b.month === month);

    if (!budget) {
        return res.status(404).json({ error: 'Budget not found' });
    }

    res.json(budget);
});

// Add salary to budget
app.post('/api/budget/:year/:month/salary', (req, res) => {
    const year = parseInt(req.params.year);
    const month = parseInt(req.params.month);
    const salary = parseFloat(req.body.amount);

    if (!salary || salary <= 0 || isNaN(salary)) {
        return res.status(400).json({ error: 'Invalid salary amount' });
    }

    // First, check if budget exists
    let budget = db.budgets.find(b => b.year === year && b.month === month);

    if (budget) {
        // Budget exists, add salary to it
        budget.initial_amount += salary;
        budget.current_amount += salary;
    } else {
        // Budget doesn't exist, create new one with salary
        budget = {
            id: db.nextBudgetId++,
            year: year,
            month: month,
            initial_amount: salary,
            current_amount: salary,
            created_at: new Date().toISOString()
        };
        db.budgets.push(budget);
    }

    saveData();
    res.json(budget);
});

// Update/Set salary for budget
app.put('/api/budget/:year/:month/salary', (req, res) => {
    const year = parseInt(req.params.year);
    const month = parseInt(req.params.month);
    const newSalary = parseFloat(req.body.amount);

    if (!newSalary || newSalary <= 0 || isNaN(newSalary)) {
        return res.status(400).json({ error: 'Invalid salary amount' });
    }

    // Find existing budget
    let budget = db.budgets.find(b => b.year === year && b.month === month);

    if (!budget) {
        return res.status(404).json({ error: 'Budget not found' });
    }

    // Calculate the difference and update current amount accordingly
    const difference = newSalary - budget.initial_amount;
    budget.initial_amount = newSalary;
    budget.current_amount += difference;

    saveData();
    res.json(budget);
});

// Clear all data
app.delete('/api/clear-all-data', (req, res) => {
    db = {
        budgets: [],
        expenses: [],
        nextBudgetId: 1,
        nextExpenseId: 1
    };
    saveData();
    res.json({ message: 'All data cleared successfully' });
});

// Add expense
app.post('/api/budget/:year/:month/expense', (req, res) => {
    const year = parseInt(req.params.year);
    const month = parseInt(req.params.month);
    const { description, amount, category, date } = req.body;

    if (!description || !amount || amount <= 0 || !category || !date) {
        return res.status(400).json({ error: 'Invalid expense data' });
    }

    if (!CATEGORIES.includes(category)) {
        return res.status(400).json({ error: 'Invalid category' });
    }

    // Get budget for the specified month
    const budget = db.budgets.find(b => b.year === year && b.month === month);

    if (!budget) {
        return res.status(404).json({ error: 'Budget not found for this month' });
    }

    // Add expense
    const newExpense = {
        id: db.nextExpenseId++,
        budget_id: budget.id,
        description: description,
        amount: amount,
        category: category,
        date: date,
        created_at: new Date().toISOString()
    };

    console.log('Creating new expense:', newExpense);
    db.expenses.push(newExpense);
    console.log('Total expenses after adding:', db.expenses.length);

    // Update budget current amount
    budget.current_amount -= amount;
    console.log('Updated budget current amount:', budget.current_amount);

    saveData();
    console.log('Data saved successfully');
    res.json(newExpense);
});

// Get expenses by date
app.get('/api/expenses/date/:date', (req, res) => {
    const date = req.params.date;

    const expenses = db.expenses
        .filter(e => e.date === date)
        .sort((a, b) => new Date(b.created_at) - new Date(a.created_at));

    res.json(expenses);
});

// Get all budgets
app.get('/api/budgets', (req, res) => {
    const sortedBudgets = db.budgets.sort((a, b) => {
        if (a.year !== b.year) return b.year - a.year;
        return b.month - a.month;
    });

    res.json(sortedBudgets);
});

// Delete expense
app.delete('/api/expense/:expenseId', (req, res) => {
    const expenseId = parseInt(req.params.expenseId);

    // Find the expense
    const expenseIndex = db.expenses.findIndex(e => e.id === expenseId);

    if (expenseIndex === -1) {
        return res.status(404).json({ error: 'Expense not found' });
    }

    const expense = db.expenses[expenseIndex];

    // Find the budget to update current amount
    const budget = db.budgets.find(b => b.id === expense.budget_id);

    if (!budget) {
        return res.status(404).json({ error: 'Budget not found' });
    }

    // Remove the expense
    db.expenses.splice(expenseIndex, 1);

    // Update budget current amount (add back the expense amount)
    budget.current_amount += expense.amount;

    saveData();
    res.json({ message: 'Expense deleted successfully' });
});

// Error handling middleware
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({ error: 'Something went wrong!' });
});

// Start server
app.listen(PORT, () => {
    console.log(`Budget Tracker server is running on http://localhost:${PORT}`);
    console.log(`Data will be saved to: ${DB_FILE}`);
});

// Graceful shutdown
process.on('SIGINT', () => {
    console.log('Shutting down gracefully...');
    saveData();
    process.exit(0);
}); 