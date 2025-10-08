from odoo import _, api, fields, models, tools
from odoo.exceptions import UserError, ValidationError

class TrainingCourse(models.Model):
    _name = "training.course"
    _description = "training_course"

    name = fields.Char(string='Name', required=True)
    description = fields.Char(string='Description')
    start_date = fields.Date(string='Start date', copy=False,default=lambda self: fields.Date.context_today(self), required=True)
    end_date = fields.Date(string='End date', copy=False, required=True)
    training_instructor_ids = fields.Many2many(comodel_name='training.instructor', relation='training_course_instructor_rel',
                                           column1='training_instructor_id', column2='training_course_id',
                                           string='Instructors')
    session_ids = fields.One2many(comodel_name='training.session',
                                inverse_name='training_course_id', string="Sessions",
                                copy=False)
    total_employee_learn = fields.Integer(string="Total employee learn", compute='_compute_total_employee_learn')

    @api.depends('session_ids.training_employee_ids')
    def _compute_total_employee_learn(self):
        for record in self:
            if len(record.session_ids):
                for line in record.session_ids:
                    record.total_employee_learn += len(line.training_employee_ids.mapped('id'))
            else:
                record.total_employee_learn += 0

    @api.constrains('start_date', 'end_date')
    def _check_date(self):
        for record in self:
            if record.start_date and record.end_date:
                if record.start_date > record.end_date:
                    raise ValidationError("Start date must be before end date.")
