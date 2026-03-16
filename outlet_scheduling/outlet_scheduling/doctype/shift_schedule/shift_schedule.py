# Copyright (c) 2026, HomeAutomator.id and contributors
# For license information, please see license.txt

from frappe.model.document import Document
from frappe.utils import formatdate


class ShiftSchedule(Document):

    def autoname(self):
        formatted_date = formatdate(self.date, "yyyy-mm-dd")
        self.name = f"{self.outlet} - {formatted_date}"

    def before_save(self):

        # keep docname synced with document name
        formatted_date = formatdate(self.date, "yyyy-mm-dd")
        self.docname = f"{self.outlet} - {formatted_date}"

        shift1_names = [r.first_name for r in self.shift_1 if r.first_name]
        shift2_names = [r.first_name for r in self.shift_2 if r.first_name]

        shift1_text = ", ".join(shift1_names) or "-"
        shift2_text = ", ".join(shift2_names) or "-"

        self.schedule_recap = f"Shift 1: {shift1_text}. Shift 2: {shift2_text}"