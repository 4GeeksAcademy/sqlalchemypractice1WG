"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
from flask import Flask, request, jsonify, url_for, Blueprint
from api.models import db, User
from api.utils import generate_sitemap, APIException
from flask_cors import CORS
from sqlalchemy import select

api = Blueprint('api', __name__)

# Allow CORS requests to this API
CORS(api)


@api.route('/hello', methods=['POST', 'GET'])
def handle_hello():

    response_body = {
        "message": "Hello! I'm a message that came from the backend, check the network tab on the google inspector and you will see the GET request"
    }

    return jsonify(response_body), 200

@api.route('/newuser', methods=['POST'])
def create_new_user():

    user = User()
    user.email = 'mickey@hotmail.com'
    user.password = 'xyz987'
    user.is_active = True

    db.session.add(user)
    db.session.commit()

    response_body = {
        'msg': 'User added'
    }

    return jsonify(response_body),200

@api.route('/allusers', methods=['GET'])
def get_all_users():

    all_users= User.query.all()
    all_users = list(map(lambda x: x.serialize(), all_users))

    #all_users = db.session.execute(select(User)).scalars().all()

    return jsonify(all_users),200
