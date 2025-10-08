from odoo import _, api, fields, models, tools
from odoo.exceptions import UserError, ValidationError

class TrainingInstructor(models.Model):
    _name = "training.instructor"
    _description = "training_instructor"

    code = fields.Char(string="Code", required=True, index=True)
    name = fields.Char(string='Name', required=True)
    email = fields.Char(string='Email')
    experience = fields.Integer(string="Experience", required=True)
    training_course_ids = fields.Many2many(comodel_name='training.course', relation='training_course_instructor_rel',
                                           column1='training_course_id', column2='training_instructor_id',
                                           string='Instructors')

    _sql_constraints = [
        ('unique_code', 'UNIQUE(code)', 'A code must be unique'),
    ]