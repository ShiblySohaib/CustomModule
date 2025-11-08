from odoo import models, fields, api

class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Hospital Patient'
    _inherit = ['mail.thread']

    name = fields.Char(string="Name", tracking=True)
    date_of_birth = fields.Date(string="DOB", tracking=True)
    gender = fields.Selection([
        ('m', 'Male'),
        ('f', 'Female'),
    ], default='m', string="Gender", tracking=True)