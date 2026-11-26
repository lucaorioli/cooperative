# Copyright 2026 Luca Orioli <lucaorioli@gmail.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models

from odoo.addons.cooperator.models.res_partner import cooperative_membership_field

from .member_category import MEMBER_TYPES, TERMINATION_REASONS


class ResPartner(models.Model):
    _inherit = "res.partner"

    l10n_it_member_type = cooperative_membership_field(
        "l10n_it_member_type",
        fields.Selection,
        string="Member Type",
        selection=MEMBER_TYPES,
    )
    l10n_it_special_category = cooperative_membership_field(
        "l10n_it_special_category", fields.Boolean, string="Special Category"
    )
    l10n_it_special_category_end = cooperative_membership_field(
        "l10n_it_special_category_end", fields.Date, string="Special Category Until"
    )
    l10n_it_admission_date = cooperative_membership_field(
        "l10n_it_admission_date", fields.Date, string="Admission Date", readonly=True
    )
    l10n_it_termination_date = cooperative_membership_field(
        "l10n_it_termination_date", fields.Date, string="Termination Date"
    )
    l10n_it_termination_reason = cooperative_membership_field(
        "l10n_it_termination_reason",
        fields.Selection,
        string="Termination Reason",
        selection=TERMINATION_REASONS,
    )
    l10n_it_encumbrances = cooperative_membership_field(
        "l10n_it_encumbrances", fields.Text, string="Encumbrances"
    )
