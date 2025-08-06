#pip list gives installed packages
#python -m venv env

from tkinter import *
import pygame
import os
from flask import Flask,redirect,render_template,request,url_for,session
import pymongo
import hashlib
import json
from face import emote
from bson import json_util
from pymongo import MongoClient as m

cluster=m("mongodb+srv://<username>:<password>@cluster0.qciym.mongodb.net/myFirstDatabase?retryWrites=true&w=majority")

db = cluster["Users"]
coll = db["Users"]

app=Flask(__name__)
app.secret_key="super secret key"

@app.route("/",methods=['POST','GET'])
def index():
    return render_template("ui.html")

@app.route("/afterlogin,methods=['POST','GET']")
def afterlogin():
    emote()
    return redirect(url_for('index'))
    
@app.route('/login', methods=['POST'])
def login():
    users = coll
    login_user = users.find_one({'name' : request.form["username"]})
    if login_user:
        pa=request.form["pass"]
        y=hashlib.sha256(pa.encode())
        d=y.hexdigest()
        print(login_user['password'])
        if login_user['password']==d:
            return redirect(url_for('afterlogin'))
           

    return 'Invalid username/password combination'


@app.route("/register",methods=["POST","GET"])
def register():
    if request.method=="POST":
        users=coll
        existing_user=users.find_one({"name":request.form["username"]})
        if existing_user is None:
            p = request.form["pass"]
            x=hashlib.sha256(p.encode())
            e=x.hexdigest()
            users.insert_one({"name":request.form["username"],"password":e,"email":request.form["email"]})
            session['username'] = request.form['username']
            return redirect(url_for('index'))
        if existing_user:
            return "The user name already exists"
    return render_template("register.html")


if __name__ == '__main__':
    app.debug=True
    app.run()


