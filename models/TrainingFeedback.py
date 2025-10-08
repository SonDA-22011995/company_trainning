from odoo import _, api, fields, models, tools
from odoo.exceptions import UserError, ValidationError

class TrainingFeedback(models.Model):
    _name = "training.feedback"
    _description = "training_feedback"

    training_employee_id = fields.Many2one(comodel_name='training.employee', string='Employee', required=True)
    training_course_id = fields.Many2one(comodel_name='training.course', string='Course', required=True)
    description = fields.Char(string='Description')
    rating = fields.Selection(
        selection=[(str(i), str(i)) for i in range(1, 6)],
        string="Rate",
        required=True
    )

    _sql_constraints = [
        ('unique_training_employee_course', 'UNIQUE(training_employee_id,training_course_id)', 'An employee must rate a course once'),
    ]

    @api.constrains('training_employee_id', 'training_course_id')
    def _check_date(self):
        for record in self:
            if self.env['training.session'].search_count(
                [
                    ('training_employee_ids', 'in', record.training_employee_id.id),
                    ('training_course_id', '=', record.training_course_id.id)
                ], limit=1) == 0:
                raise ValidationError("Employee must join in training course")
