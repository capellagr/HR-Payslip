import os
import math
from typing import List
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from Models.salary_dto import SalaryDTO
import PyPDF2
import io

class PayslipGenerator:
    def __init__(self):
        # Register Vietnamese font if available
        self._register_fonts()
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _register_fonts(self):
        """Register Vietnamese fonts for proper text rendering"""
        try:
            # Try to register common Vietnamese fonts
            font_paths = [
                "C:/Windows/Fonts/arial.ttf",
                "C:/Windows/Fonts/tahoma.ttf",
                "/System/Library/Fonts/Arial.ttf",  # macOS
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"  # Linux
            ]
            
            for font_path in font_paths:
                if os.path.exists(font_path):
                    pdfmetrics.registerFont(TTFont('Vietnamese', font_path))
                    print(f"✅ Registered font: {font_path}")
                    return
            
            print("⚠️ No Vietnamese fonts found, using default")
        except Exception as e:
            print(f"⚠️ Font registration failed: {e}")
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles for Vietnamese text"""
        # Title style
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=18,
            spaceAfter=20,
            alignment=TA_CENTER,
            fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'
        )
        
        # Header style
        self.header_style = ParagraphStyle(
            'CustomHeader',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceAfter=10,
            fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'
        )
        
        # Normal text style
        self.normal_style = ParagraphStyle(
            'CustomNormal',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6,
            fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'
        )
    
    def format_currency(self, value: float) -> str:
        """Format currency values with Vietnamese format"""
        if value is None or value == 0:
            return "0"
        # Kiểm tra NaN
        if str(value).lower() == 'nan' or (isinstance(value, float) and math.isnan(value)):
            return "0"
        try:
            return f"{float(value):,.0f}"
        except (ValueError, TypeError):
            return "0"
    
    def format_date(self, date_str: str) -> str:
        """Format date string"""
        if not date_str or str(date_str).lower() == "nan":
            return ""
        return str(date_str)
    
    def create_pdf(self, salary_dto: SalaryDTO) -> bytes:
        """Create PDF payslip using ReportLab, layout giống mẫu ảnh"""
        import tempfile
        from reportlab.lib.enums import TA_RIGHT
        from reportlab.platypus import Table, TableStyle, Paragraph, Spacer
        from reportlab.lib import colors
        from reportlab.lib.units import mm

        with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as tmp_file:
            tmp_path = tmp_file.name

        try:
            doc = SimpleDocTemplate(tmp_path, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=12*mm, bottomMargin=12*mm)
            story = []
            
            # Định nghĩa độ rộng chuẩn cho tất cả bảng
            total_width = 174*mm  # Chiều rộng page - margins

            # Header chào hỏi
            header_text = (
                '<b>Kính gửi: Anh/chị {name},</b><br/>'
                'Phòng Quản trị Nhân sự - Ban Quản trị Nguồn Nhân lực trân trọng gửi tới anh/chị thông tin chi tiết về thu nhập tháng <b>{month}</b>, cụ thể như sau:'
            ).format(name=salary_dto.employee_fullname, month=salary_dto.file_subject)
            story.append(Paragraph(header_text, ParagraphStyle('header', fontSize=11, leading=15, fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica', spaceAfter=8)))

            # Tiêu đề lớn
            title = f'<b>PHIẾU LƯƠNG THÁNG 6/2025</b>'
            story.append(Paragraph(title, ParagraphStyle('title', fontSize=16, alignment=TA_CENTER, fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica', spaceAfter=10)))

            # Bảng thông tin nhân viên
            info_data = [
                ["Mã nhân viên:", str(salary_dto.employee_code), "Ngày vào làm việc:", self.format_date(salary_dto.entry_date)],
                ["Họ và tên", str(salary_dto.employee_fullname), "", ""],
                ["Chức danh:", str(salary_dto.employee_position), "", ""]
            ]
            info_table = Table(info_data, colWidths=[43.5*mm, 43.5*mm, 43.5*mm, 43.5*mm])
            info_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('SPAN', (1,1), (3,1)),
                ('SPAN', (1,2), (3,2)),
                ('GRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BACKGROUND', (0,0), (-1,-1), colors.white),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('TOPPADDING', (0,0), (-1,-1), 0),
            ]))
            story.append(info_table)
            story.append(Spacer(1, 6))

            # I. Thông tin về ngày công
            section1_style = ParagraphStyle('section1', 
                fontSize=11, 
                textColor=colors.white, 
                backColor=colors.green, 
                leftIndent=0, 
                rightIndent=0,
                spaceBefore=6, 
                spaceAfter=4, 
                borderPadding=6,
                fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica')
            story.append(Paragraph('<b>I. THÔNG TIN VỀ NGÀY CÔNG</b>', section1_style))
            work_data = [
                ["Tổng công tiêu chuẩn:", self.format_currency(salary_dto.standard_labor)],
                ["Tổng ngày công thực tế tính lương:", self.format_currency(salary_dto.actual_work_days)]
            ]
            work_table = Table(work_data, colWidths=[130*mm, 44*mm])
            work_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('GRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BACKGROUND', (0,0), (-1,-1), colors.white),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('TOPPADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(work_table)
            story.append(Spacer(1, 8))

            # II. Tổng thu nhập
            section2_title = Paragraph('<b>II. TỔNG THU NHẬP</b>', ParagraphStyle('section2_title', fontSize=11, textColor=colors.white, fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'))
            section2_value = Paragraph('<font color="white"><b>{}</b></font>'.format(self.format_currency(salary_dto.total_salary)), ParagraphStyle('section2_value', fontSize=11, alignment=TA_RIGHT, fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'))
            
            section2_data = [[section2_title, section2_value]]
            section2_table = Table(section2_data, colWidths=[130*mm, 44*mm])
            section2_table.setStyle(TableStyle([
                ('ALIGN', (0,0), (0,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('BACKGROUND', (0,0), (-1,-1), colors.green),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(section2_table)
            income_data = [
                ["", "Tiêu chuẩn", "Thực tế"],
                ["1. Lương cơ bản", self.format_currency(salary_dto.standard_basic_salary), self.format_currency(salary_dto.actual_basic_salary)],
                ["2. Thưởng hiệu quả công việc", self.format_currency(salary_dto.standard_work_efficiency_score), self.format_currency(salary_dto.actual_work_efficiency_score)],
                ["3. Phụ cấp đặc thù công việc", self.format_currency(salary_dto.standard_allowance), self.format_currency(salary_dto.actual_allowance)],
                ["4. Hỗ trợ ăn ca", "35,000/ngày", self.format_currency(salary_dto.meal_support)],
                ["5. Hỗ trợ gửi xe", "200,000/tháng", self.format_currency(salary_dto.parking_support)],
                ["6. Thưởng Lễ / Tết khác/Truy lĩnh lương", "", self.format_currency(salary_dto.welfare)],
                ["7. Các khoản khác (truy lĩnh/tạm ứng...)", "", self.format_currency(salary_dto.other_amounts)]
            ]
            income_table = Table(income_data, colWidths=[86*mm, 44*mm, 44*mm])
            income_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (1,1), (-1,-1), 'RIGHT'),
                ('ALIGN', (0,0), (-1,0), 'CENTER'),
                ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
                ('GRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('TOPPADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(income_table)
            story.append(Spacer(1, 8))

            # III. Các khoản trừ theo quy định
            section3_style = ParagraphStyle('section3', 
                fontSize=11, 
                textColor=colors.white, 
                backColor=colors.green, 
                leftIndent=0, 
                rightIndent=0,
                spaceBefore=6, 
                spaceAfter=4, 
                borderPadding=6,
                fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica')
            story.append(Paragraph('<b>III. CÁC KHOẢN TRỪ THEO QUY ĐỊNH</b>', section3_style))
            deduction_data = [
                ["1. BHXH (10.5%) và CĐ phí (1%) theo lương cơ bản", self.format_currency(salary_dto.bhxh_amount)],
                ["2. Thuế TNCN", self.format_currency(salary_dto.tncn_tax)],
                ["3. Khấu trừ tạm ứng", self.format_currency(salary_dto.advance_deduction)],
                ["4. Các khoản truy thu khác (Tạm ứng)", self.format_currency(salary_dto.other_recoveries)]
            ]
            deduction_table = Table(deduction_data, colWidths=[130*mm, 44*mm])
            deduction_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (0,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('GRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BACKGROUND', (0,0), (-1,-1), colors.white),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('TOPPADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(deduction_table)
            story.append(Spacer(1, 8))

            # IV. Thu nhập thực lĩnh
            section4_style = ParagraphStyle('section4', 
                fontSize=12, 
                textColor=colors.white, 
                backColor=colors.green, 
                leftIndent=0, 
                rightIndent=0,
                spaceBefore=6, 
                spaceAfter=4, 
                borderPadding=6,
                alignment=TA_LEFT,
                fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica')
            
            # Tạo bảng với Paragraph để render HTML
            title_para = Paragraph('<b>IV. THU NHẬP THỰC LĨNH (II-III)</b>', ParagraphStyle('final_title', fontSize=12, textColor=colors.white, fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'))
            value_para = Paragraph('<font color="yellow"><b>{}</b></font>'.format(self.format_currency(salary_dto.net_salary)), ParagraphStyle('final_value', fontSize=12, alignment=TA_RIGHT, fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'))
            
            final_data = [[title_para, value_para]]
            final_table = Table(final_data, colWidths=[130*mm, 44*mm])
            final_table.setStyle(TableStyle([
                ('ALIGN', (0,0), (0,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('BACKGROUND', (0,0), (-1,-1), colors.green),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(final_table)

            # Chú thích cuối trang
            note = (
                'Mọi thắc mắc Anh/chị vui lòng liên hệ Ms Hoàng Thị Hương – Tel: 0982359689 – Email: '
                '<a href="mailto:huong.ht@cpgvella.com.vn"><font color="#0000ff">huong.ht@cpgvella.com.vn</font></a>.<br/>'
                '<i>CBNV có trách nhiệm bảo mật phần lương chi tiết của mình. Trường hợp tiết lộ cho bên thứ 3 hoặc cố tình tìm hiểu lương của người khác sẽ bị xử lý kỷ luật như trường hợp tiết lộ bí mật kinh doanh của Công ty./.</i>'
            )
            story.append(Spacer(1, 10))
            story.append(Paragraph(note, ParagraphStyle('note', fontSize=9, leading=12, fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Helvetica', textColor=colors.black, spaceBefore=8, spaceAfter=2)))

            doc.build(story)
            with open(tmp_path, 'rb') as f:
                pdf_content = f.read()
            return pdf_content
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
    
    def add_password_to_pdf(self, pdf_content: bytes, password: str) -> bytes:
        """Thêm mật khẩu vào PDF"""
        try:
            # Đọc PDF từ bytes
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_content))
            pdf_writer = PyPDF2.PdfWriter()
            
            # Copy tất cả pages
            for page in pdf_reader.pages:
                pdf_writer.add_page(page)
            
            # Thêm mật khẩu
            pdf_writer.encrypt(password)
            
            # Ghi ra bytes
            output_buffer = io.BytesIO()
            pdf_writer.write(output_buffer)
            output_buffer.seek(0)
            
            return output_buffer.getvalue()
        except Exception as e:
            print(f"⚠️ Lỗi khi thêm mật khẩu: {e}")
            return pdf_content  # Trả về PDF gốc nếu có lỗi
    
    def generate_pdf(self, salary_dto: SalaryDTO, use_password: bool = True) -> bytes:
        """Generate PDF payslip với tùy chọn mật khẩu"""
        pdf_content = self.create_pdf(salary_dto)
        
        if use_password and salary_dto.CCCD:
            # Sử dụng CCCD làm mật khẩu
            password = str(salary_dto.CCCD).strip()
            if password:
                print(f"🔒 Thêm mật khẩu cho PDF: {salary_dto.employee_code} (password: {password})")
                return self.add_password_to_pdf(pdf_content, password)
        
        return pdf_content
    
    def generate_payslips(self, salary_dtos: List[SalaryDTO], use_password: bool = True) -> List[tuple]:
        """Generate multiple payslips với tùy chọn mật khẩu"""
        results = []
        for salary_dto in salary_dtos:
            try:
                pdf_content = self.generate_pdf(salary_dto, use_password)
                # Format: TBL202507_Nguyễn Văn A.pdf
                filename = f"{salary_dto.file_subject}_{salary_dto.employee_fullname}.pdf"
                results.append((filename, pdf_content))
            except Exception as e:
                print(f"Error generating payslip for {salary_dto.employee_code}: {e}")
                results.append((f"error_{salary_dto.employee_code}.txt", str(e).encode()))
        return results
    
    def save_payslip(self, salary_dto: SalaryDTO, output_path: str = None, use_password: bool = True) -> bool:
        """Save payslip to file với tùy chọn mật khẩu"""
        try:
            pdf_content = self.generate_pdf(salary_dto, use_password)
            
            # Nếu không có output_path, tự động tạo tên file
            if output_path is None:
                output_path = f"{salary_dto.file_subject}_{salary_dto.employee_fullname}.pdf"
            
            with open(output_path, 'wb') as f:
                f.write(pdf_content)
            print(f"✅ Saved payslip: {output_path}")
            return True
        except Exception as e:
            print(f"Error saving payslip: {e}")
            return False 