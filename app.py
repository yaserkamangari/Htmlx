from flask import Flask,render_template,request,redirect
from models import *


app = Flask(__name__)
app.debug=True
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///gpr.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()
@app.route('/')
def index():
    items=db.session.query(Tel).all()
    return render_template('index.html', items=items)

@app.route('/add', methods=['POST'])
def add_item():
    if request.method=='POST':
        new=Tel(
            fname=request.form['fname'],
            lname=request.form['lname'],
            tel=request.form['tel']
        )
        db.session.add(new)
        db.session.commit()
    items=db.session.query(Tel).all()
    return render_template('_item_list.html', items=items)



@app.route('/delete/<int:item_id>', methods=['POST'])
def delete_item(item_id):
    item = Tel.query.get(item_id)
    if item:
        db.session.delete(item)
        db.session.commit()
    items = Tel.query.all()
    return render_template('_item_list.html', items=items)

@app.route('/edit/<int:item_id>')
def edit_form(item_id):
    item = Tel.query.get(item_id)
    if item:
        return render_template('_edit_form.html', item=item)
    return '', 404

@app.route('/update/<int:item_id>', methods=['POST'])
def update_item(item_id):
    item = Tel.query.get(item_id)
    new_fname = request.form.get('fname')
    new_lname = request.form.get('lname')
    new_tel = request.form.get('tel')
    if item and new_fname:
        item.fname = new_fname
        item.lname = new_lname
        item.tel = new_tel
        db.session.commit()
    items = Tel.query.all()
    return render_template('_item_list.html', items=items)



if __name__ == '__main__':
    app.run(debug=True)