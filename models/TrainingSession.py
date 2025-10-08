from odoo import _, api, fields, models, tools
from odoo.exceptions import UserError, ValidationError

class TrainingSession(models.Model):
    _name = "training.session"
    _description = "training_session"

    training_course_id = fields.Many2one(comodel_name='training.course', string='Course')
    date = fields.Date(string='Date', copy=False,default=lambda self: fields.Date.context_today(self), required=True)
    address = fields.Char(string='Address')
    description = fields.Char(string='Description')
    training_employee_ids = fields.Many2many(comodel_name='training.employee', relation='training_employee_session_rel',
                                           column1='training_employee_id', column2='training_session_id',
                                           string='Employees')

    @api.constrains('date')
    def _check_date(self):
        for record in self:
            if record.training_course_id.start_date and record.training_course_id.end_date:
                if record.date > record.training_course_id.end_date or record.date < record.training_course_id.start_date:
                    raise ValidationError("Date session must between start date and end date")
