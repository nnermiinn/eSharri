
from backend.application.reports.create_report import create_report
from backend.application.reports.get_reports import get_reports
from backend.application.reports.update_report_status import update_report_status


# 1. Krijimi i raportimit
report = create_report(
    report_id=1,
    title="Problem me ndricimin publik",
    description="Dritat ne rrugen kryesore nuk funksionojne."
)

print("Raportimi u krijua:", report)


# 2. Marrja e raportimeve
reports = get_reports([report])

print("Lista e raportimeve:", get_reports(reports))


# 3. Perditesimi i statusit
update_report_status(report, "In Progress")

print("Statusi i ri:", report.status)
