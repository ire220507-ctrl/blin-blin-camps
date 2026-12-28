from odoo import models, fields

class Tarea(models.Model):
    _name = 'gestion.tarea'
    _description = 'Tarea'

    nombre = fields.Char(required=True)
    prioridad = fields.Selection([
        ('baja', 'Baja'),
        ('media', 'Media'),
        ('alta', 'Alta')
    ], default='media')

    fecha_limite = fields.Date()
    horas_estimadas = fields.Float()
    notas = fields.Text()
