# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl-3.0-standalone.html).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountantAssuranceReport(YamlTransactionCase):
    """Scenario tests for ``accountant.assurance_report``."""

    def test_allowed_opinion(self):
        """Check the opinions offered for each kind of service."""
        self.run_yaml_scenario("test_data_allowed_opinion.yaml")
