
from odoo import models, fields


class Etiqueta(models.Model):
    _name = 'gestion.etiqueta'
    _description = 'Etiqueta'

    nombre = fields.Char(required=True)
    color = fields.Integer()
