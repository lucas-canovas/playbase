from flask import Blueprint

desenvolvedoras_bp = Blueprint("desenvolvedoras", __name__)

from . import routes
