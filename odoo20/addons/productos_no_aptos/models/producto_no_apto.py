from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class ProductoNoApto(models.Model):
    _name = 'producto.no.apto'
    _description = 'Producto no apto para venta'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'fecha desc, id desc'

    name = fields.Char(
        string='Referencia', required=True, copy=False,
        readonly=True, default='Nuevo')
    product_id = fields.Many2one(
        'product.product', string='Producto', required=True, tracking=True)
    cantidad = fields.Float(string='Cantidad', default=1.0, required=True, tracking=True)
    motivo = fields.Selection([
        ('reparar', 'Para reparar'),
        ('no_apto', 'No apto para venta'),
        ('merma_parcial', 'Merma parcial'),
        ('deterioro_total', 'Deterioro total'),
    ], string='Clasificación', required=True, tracking=True)
    descripcion = fields.Text(string='Descripción del problema')
    fecha = fields.Date(string='Fecha', default=fields.Date.context_today, required=True)

    responsable_id = fields.Many2one(
        'res.users', string='Jefe de tienda',
        default=lambda self: self.env.user, tracking=True)
    aprobado_por_id = fields.Many2one('res.users', string='Aprobado por', readonly=True)

    company_id = fields.Many2one(
        'res.company', string='Compañía', required=True,
        default=lambda self: self.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id')
    costo_unitario = fields.Monetary(
        string='Costo unitario', currency_field='currency_id',
        compute='_compute_costo_unitario', store=True, readonly=False)
    valor_perdida = fields.Monetary(
        string='Valor de pérdida', currency_field='currency_id',
        compute='_compute_valor_perdida', store=True)

    state = fields.Selection([
        ('borrador', 'Borrador'),
        ('pendiente', 'Pendiente de aprobación'),
        ('aprobado', 'Aprobado'),
        ('rechazado', 'Rechazado'),
        ('reparado', 'Reparado'),
        ('destruido', 'Destruido'),
    ], string='Estado', default='borrador', required=True, tracking=True)

    # ---------- Campos calculados ----------
    @api.depends('product_id')
    def _compute_costo_unitario(self):
        for rec in self:
            rec.costo_unitario = rec.product_id.standard_price

    @api.depends('cantidad', 'costo_unitario')
    def _compute_valor_perdida(self):
        for rec in self:
            rec.valor_perdida = rec.cantidad * rec.costo_unitario

    # ---------- Validaciones ----------
    @api.constrains('cantidad')
    def _check_cantidad(self):
        for rec in self:
            if rec.cantidad <= 0:
                raise ValidationError('La cantidad debe ser mayor a cero.')

    @api.ondelete(at_uninstall=False)
    def _unlink_solo_borrador(self):
        if any(rec.state != 'borrador' for rec in self):
            raise UserError('Solo se pueden eliminar registros en estado Borrador.')

    # ---------- Secuencia ----------
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nuevo') == 'Nuevo':
                vals['name'] = self.env['ir.sequence'].next_by_code('producto.no.apto') or 'Nuevo'
        return super().create(vals_list)

    # ---------- Flujo de estados ----------
    def action_enviar(self):
        for rec in self:
            if rec.state != 'borrador':
                raise UserError('Solo se pueden enviar registros en Borrador.')
        self.write({'state': 'pendiente'})

    def action_aprobar(self):
        for rec in self:
            if rec.state != 'pendiente':
                raise UserError('Solo se pueden aprobar registros pendientes.')
        self.write({'state': 'aprobado', 'aprobado_por_id': self.env.uid})

    def action_rechazar(self):
        self.write({'state': 'rechazado'})

    def action_finalizar(self):
        for rec in self:
            if rec.state != 'aprobado':
                raise UserError('El registro debe estar aprobado.')
            rec.state = 'reparado' if rec.motivo == 'reparar' else 'destruido'

    def action_borrador(self):
        self.write({'state': 'borrador', 'aprobado_por_id': False})