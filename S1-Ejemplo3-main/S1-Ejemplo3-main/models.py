from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class Usuario(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    usuario = db.Column(db.String(80), unique=True, nullable=False)
    celular = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    es_admin = db.Column(db.Boolean, default=False)
    saldo = db.Column(db.Float, default=10000)
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __init__(self, nombre, usuario, celular, email, password_hash, es_admin=False):
        self.nombre = nombre
        self.usuario = usuario
        self.celular = celular
        self.email = email
        self.password_hash = password_hash
        self.es_admin = es_admin
    
    def __repr__(self):
        return f'<Usuario {self.usuario}>'
    
class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)
    marca = db.Column(db.String(100), nullable=False)
    modelo = db.Column(db.String(100), nullable=False)
    categoria = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer)

class Venta(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    producto_id = db.Column(db.Integer, db.ForeignKey('producto.id'))
    
    cantidad = db.Column(db.Integer, default=1)
    total = db.Column(db.Float)
    
    fecha = db.Column(db.DateTime, default=datetime.utcnow)