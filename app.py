from flask import Flask, request

app = Flask(__name__)

students = []

@app.route('/add')
def add():
    name = request.args.get('name')
    students.append(name)
    return "Student Added"

@app.route('/view')
def view():
    return str(students)

if __name__ == '__main__':
    app.run(debug=True)
