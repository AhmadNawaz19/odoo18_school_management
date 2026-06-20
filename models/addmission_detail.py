from email.policy import default

from odoo import api, fields, models
from datetime import date


class AddmissionDetail(models.Model):
    _name = 'addmission.detail'
    _inherit = ['student.record']
    _description = 'Addmission Detail'

    currency_id = fields.Many2one(
        'res.currency',
        default='PKR'
    )

    student_id = fields.Many2one('student.record', string='Student Id')
    real_student_id = fields.Integer(related='student_id.student_id', store=True)
    fees = fields.Monetary(string='Fees', currency_field='currency_id')
    addmission_date = fields.Datetime(
        string='Addmission Date',
        store=True, readonly=False,
        compute='_compute_addmission_date'
    )
    status = fields.Selection([('cancelled', 'Cancelled'), ('confirm', 'Confirm')], string='Status')
    address = fields.Html(string='Address')

    @api.model
    def create(self, vals):
        vals['currency_id'] = 160
        print(vals)
        return super().create(vals)

    @api.onchange('student_id')
    def _onchange_ref(self):
        if self.student_id:
            self.name = self.student_id.name
            self.class_name = self.student_id.class_name

    @api.depends('real_student_id')
    def _compute_addmission_date(self):
        today = date.today()
        for record in self:
            if record.real_student_id and not record.addmission_date:
                record.addmission_date = today
            else:
                record.addmission_date = record.addmission_date

    def Confirm(self):
        for record in self:
            record.status = 'confirm'

    def Cancelled(self):
        for record in self:
            record.status = 'cancelled'

    def set_confirm(self):
        for record in self:
            record.status = 'confirm'

    def set_cancelled(self):
        for record in self:
            record.status = 'cancelled'
