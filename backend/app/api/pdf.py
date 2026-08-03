from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse

from services.report_service import report_service
from services.pdf_service import pdf_service
from utils.dependencies import get_current_user

router = APIRouter()


@router.get("/report/{report_id}/pdf")
def download_pdf(
    report_id: str,
    current_user=Depends(get_current_user)
):

    print("=" * 50)
    print("PDF DOWNLOAD REQUEST")
    print("REPORT ID:", report_id)

    report = report_service.get_report(
        report_id,
        current_user["_id"]
    )

    print("REPORT FOUND:", report is not None)

    if report is None:

        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    filename = f"{report_id}.pdf"

    try:

        filepath = pdf_service.generate_pdf(
            report,
            filename
        )

        print("PDF GENERATED:", filepath)

        return FileResponse(
            path=filepath,
            media_type="application/pdf",
            filename="LaunchPilot_Report.pdf"
        )

    except Exception as e:

        print("PDF ERROR:", str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )