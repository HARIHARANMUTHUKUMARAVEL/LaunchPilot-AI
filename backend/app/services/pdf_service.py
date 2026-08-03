import os

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


class PDFService:

    def generate_pdf(self, report, filename):

        if report is None:
            raise Exception("Report is None")

        os.makedirs(
            "generated_reports",
            exist_ok=True
        )

        filepath = os.path.join(
            "generated_reports",
            filename
        )

        doc = SimpleDocTemplate(filepath)

        styles = getSampleStyleSheet()

        elements = []

        elements.append(
            Paragraph(
                "LaunchPilot AI Business Report",
                styles["Title"]
            )
        )

        elements.append(
            Spacer(1, 20)
        )

        for key, value in report.items():

            if value is None:
                value = "No Data"

            try:

                elements.append(
                    Paragraph(
                        key.replace("_", " ").title(),
                        styles["Heading2"]
                    )
                )

                text = str(value)

                text = text.replace("&", "&amp;")
                text = text.replace("<", "&lt;")
                text = text.replace(">", "&gt;")
                text = text.replace("\n", "<br/>")

                elements.append(
                    Paragraph(
                        text,
                        styles["BodyText"]
                    )
                )

                elements.append(
                    Spacer(1, 10)
                )

            except Exception as e:

                elements.append(
                    Paragraph(
                        f"Error rendering section {key}: {str(e)}",
                        styles["BodyText"]
                    )
                )

        doc.build(elements)

        return filepath


pdf_service = PDFService()