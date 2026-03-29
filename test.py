from app import app, db, Task
from datetime import date

with app.app_context():
    # Add sample tasks
    task1 = Task(title='Complete Flask project', description='Build a full todo app with all features', due_date=date(2024, 12, 31), priority='High')
    task2 = Task(title='Learn SQLAlchemy', description='Master database operations in Flask', priority='Medium')
    task3 = Task(title='Deploy to production', description='Set up server and deploy the app', due_date=date(2025, 1, 15), priority='Low')

    db.session.add(task1)
    db.session.add(task2)
    db.session.add(task3)
    db.session.commit()

    print("Sample tasks added successfully!")

    # Test toggle complete
    task = Task.query.filter_by(title='Complete Flask project').first()
    if task:
        task.completed = True
        db.session.commit()
        print(f"Task '{task.title}' marked as completed!")

    # Test edit
    task = Task.query.filter_by(title='Learn SQLAlchemy').first()
    if task:
        task.title = 'Master SQLAlchemy'
        db.session.commit()
        print(f"Task edited to '{task.title}'!")

    # Test delete
    task = Task.query.filter_by(title='Deploy to production').first()
    if task:
        db.session.delete(task)
        db.session.commit()
        print(f"Task '{task.title}' deleted!")

    # List all tasks
    tasks = Task.query.all()
    print(f"\nTotal tasks: {len(tasks)}")
    for t in tasks:
        status = 'Completed' if t.completed else 'Pending'
        print(f"- {t.title} ({status})")