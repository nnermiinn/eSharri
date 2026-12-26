
from datetime import datetime

from backend.domain.reports.problem_report import ProblemReport
from backend.domain.reports.problem_category import ProblemCategory
from backend.domain.reports.location import Location
from backend.domain.reports.report_status_history import ReportStatusHistory


# 1. Testimi i kategorise
category = ProblemCategory(
    category_id=1,
    name="Infrastrukture",
    description="Probleme me rruget dhe ndricimin publik"
)

# 2. Testimi i lokacionit
location = Location(
    location_id=1,
    village="Dragash",
    area_description="Rruga kryesore"
)

# 3. Testimi i raportimit
report = ProblemReport(
    report_id=1,
    title="Ndricimi publik nuk funksionon",
    description="Dritat ne rrugen kryesore nuk funksionojne.",
    created_at=datetime.now(),
    status="Pending"
)

# 4. Testimi i historikut te statusit
history = ReportStatusHistory(
    history_id=1,
    old_status="Pending",
    new_status="In Progress",
    changed_at=datetime.now()
)

print("Kategoria:", category)
print("Lokacioni:", location)
print("Raportimi:", report)
print("Historiku:", history)
