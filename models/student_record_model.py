from typing import Self

from odoo import api, fields, models
from odoo.api import ValuesType


# from odoo.exceptions import ValidationError

class StudentRecord(models.Model):
    _name = 'student.record'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Student Record'


    ref = fields.Char(string='Reference', readonly=True)
    student_id = fields.Integer(string='Student ID')
    name = fields.Char(string='Student Name')
    class_name = fields.Char(string='Student Class')
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string='Gender')
    active = fields.Boolean(string='Active', default=True)
    image = fields.Binary(string='Image')
    # @api.constrains('student_id')
    # def _check_student_id(self):
    #     for record in self:
    #         if record.student_id <= 0:
    #             raise ValidationError('Student ID must be greater than 0')

    def _compute_display_name(self):
        for record in self:
            # 1. Check if the context flag from the XML view is present
            if self.env.context.get('show_custom_name') and record.name:
                record.display_name = f"{record.name} ({record.student_id})"

            # 2. Default behavior for list views, kanban, and everywhere else
            else:
                record.display_name = record.name

    def test(self):
        print('the test method hit...')
        pass

    @api.model
    def create(self, vals):
        vals['ref'] = self.env['ir.sequence'].next_by_code('student.record')
        return super(StudentRecord, self).create(vals)

    @api.autovacuum
    def _vacume_Fun(self):
        print('the vacuum method hit...')