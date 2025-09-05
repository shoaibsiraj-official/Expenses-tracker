from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

app = (__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///project.db"
app.config['SQLALCHEMY_DATABASE_MODIFICATIONS'] = False
db = SQLAlchemy()

class User(db.Model,UserMixin):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(100),unique = True, nullable = False)
    password  = db.Colun(db.string(200), nullable = False)


class Expense(db.Model):
    id = db.Colunm(db.Integer, primary_key = True)
    title = db.Column(db.string(100),nullable = False)
    amount = db.Column(db.Float, nullable = False)
    date = db.Column(db.String(20),nullable = False)
    user_id = db.Column(db.Integer,db.Foreignkey('user_id'))
    category_id = db.Column(db.Integer,db.Foreignkey('category_id'))

