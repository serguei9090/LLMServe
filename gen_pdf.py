from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_sample_pdf(path):
    c = canvas.Canvas(path, pagesize=letter)
    width, height = letter
    
    # Page 1
    c.drawString(100, height - 100, "LLMServe Architecture Documentation")
    c.drawString(100, height - 120, "1. Introduction")
    c.drawString(100, height - 140, "This document describes the local LLM serving infrastructure.")
    c.drawString(100, height - 160, "It uses SGLang and vLLM for high performance.")
    c.showPage()
    
    # Page 2
    c.drawString(100, height - 100, "2. Technical Details")
    c.drawString(100, height - 120, "We use Docker Compose for orchestration.")
    c.drawString(100, height - 140, "The AIOps log analyzer connects to port 21000.")
    c.showPage()
    
    c.save()

if __name__ == "__main__":
    create_sample_pdf("pdf/sample_architecture.pdf")
    print("Created pdf/sample_architecture.pdf")
