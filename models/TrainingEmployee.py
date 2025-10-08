from odoo import _, api, fields, models, tools
from odoo.exceptions import UserError, ValidationError

class TrainingEmployee(models.Model):
    _name = "training.employee"
    _description = "training_employee"

    code = fields.Char(string="Code", required=True, index=True)
    name = fields.Char(string='Name', required=True)
    email = fields.Char(string='Email', required=True)
    department_id = fields.Many2one(comodel_name='hr.department', string='Departments')
    training_course_ids = fields.Many2many(comodel_name='training.course', relation='training_employee_course_rel', column1='training_course_ids', column2='training_employee_id', string='Courses')

    _sql_constraints = [
        ('unique_code', 'UNIQUE(code)', 'A code must be unique'),
    ]