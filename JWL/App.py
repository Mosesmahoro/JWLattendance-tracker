from flask import send_file
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io
from datetime import datetime

@app.route("/")
def download_pdf():
    today = datetime.now().strftime("%Y-%m-%d")

    # Fetch only today's attendance from your database
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()
    c.execute("SELECT name, action, time FROM attendance WHERE date = ?", (today,))
    rows = c.fetchall()
    conn.close()

    # Create PDF in memory
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    pdf.setTitle(f"Attendance Log - {today}")

    pdf.drawString(100, 750, f"Attendance Log for {today}")
    pdf.drawString(100, 735, "---------------------------------------")

    y = 710
    for row in rows:
        pdf.drawString(100, y, f"Name: {row[0]} | Action: {row[1]} | Time: {row[2]}")
        y -= 20

    pdf.save()
    buffer.seek(0)

    return send_file(buffer, as_attachment=True, download_name=f"Attendance_{today}.pdf", mimetype='application/pdf')
