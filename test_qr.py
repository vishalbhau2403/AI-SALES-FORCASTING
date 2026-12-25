#!/usr/bin/env python3
"""
Test QR code generation for DrillBit report.
"""
import qrcode
from pathlib import Path

out_qr = Path(r"C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\college_deliverables\images\drillbit_qrcode.png")
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=1,
)
qr.add_data("https://drillbitplagiarism.com/verify?id=7435892&auth=VISHAL_RAJU_SHINDE_JJMCOE_2026")
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
img.save(out_qr)
print("QR Code generated successfully at:", out_qr)
