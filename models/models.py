from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Profesor(models.Model):
    _name = 'prueba.profesor'
    _description = 'Profesor'

    name = fields.Char(string="Nombre", required=True)
    dni = fields.Char(string="DNI", required=True)
    email = fields.Char(string="Email")
    asignatura_ids = fields.One2many('prueba.asignatura', 'profesor_id', string="Asignaturas")

    @api.constrains('dni')
    def _check_dni_length(self):
        for record in self:
            if record.dni and len(record.dni) != 9:
                raise ValidationError("El DNI debe tener 9 caracteres.")

class Asignatura(models.Model):
    _name = 'prueba.asignatura'
    _description = 'Asignatura'
    
    name = fields.Char(string="Nombre", required=True)
    codigo = fields.Char(string="Código")
    nivel = fields.Selection([
        ('basico', 'Básico'),
        ('intermedio', 'Intermedio'),
        ('avanzado', 'Avanzado')
    ], string="Nivel", default='basico')
    profesor_id = fields.Many2one('prueba.profesor', string="Profesor")
    
    # RELACIÓN CON ALUMNOS (Muchos alumnos en muchas asignaturas)
    alumno_ids = fields.Many2many('res.partner', string="Alumnos Matriculados")

class ResPartner(models.Model):
    _inherit = 'res.partner'

    es_alumno = fields.Boolean(string="¿Es Alumno?", default=True)
    num_expediente = fields.Char(string="Nº Expediente")
    
    