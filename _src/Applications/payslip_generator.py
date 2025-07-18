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
            # Try to register common Vietnamese fonts (regular and bold)
            font_configs = [
                {
                    'regular': "C:/Windows/Fonts/arial.ttf",
                    'bold': "C:/Windows/Fonts/arialbd.ttf"
                },
                {
                    'regular': "C:/Windows/Fonts/tahoma.ttf", 
                    'bold': "C:/Windows/Fonts/tahomabd.ttf"
                },
                {
                    'regular': "/System/Library/Fonts/Arial.ttf",  # macOS
                    'bold': "/System/Library/Fonts/Arial Bold.ttf"
                },
                {
                    'regular': "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",  # Linux
                    'bold': "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
                }
            ]
            
            for config in font_configs:
                if os.path.exists(config['regular']):
                    # Register regular font
                    pdfmetrics.registerFont(TTFont('Vietnamese', config['regular']))
                    print(f"✅ Registered regular font: {config['regular']}")
                    
                    # Register bold font if available
                    if os.path.exists(config['bold']):
                        pdfmetrics.registerFont(TTFont('Vietnamese-Bold', config['bold']))
                        print(f"✅ Registered bold font: {config['bold']}")
                    else:
                        # Use regular font as fallback for bold
                        pdfmetrics.registerFont(TTFont('Vietnamese-Bold', config['regular']))
                        print(f"⚠️ Bold font not found, using regular as fallback")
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
            # Header chào hỏi - split into two paragraphs for better control
            greeting_style = ParagraphStyle('greeting', 
                fontSize=11, 
                leading=15, 
                fontName='Vietnamese-Bold' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times-Bold', 
                spaceAfter=4)
            greeting = Paragraph('Kính gửi: Anh/chị {},'.format(salary_dto.employee_fullname), greeting_style)
            story.append(greeting)
            
            # Header text với chỉ "tháng 6" in đậm
            header_style = ParagraphStyle('header', 
                fontSize=11, 
                leading=15, 
                fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times New Roman', 
                spaceAfter=8)
            
            header_text = 'Phòng Quản trị Nhân sự - Ban Quản trị Nguồn Nhân lực trân trọng gửi tới anh/chị thông tin chi tiết về thu nhập <b>tháng {}</b>, cụ thể như sau:'.format(salary_dto.month)
            story.append(Paragraph(header_text, header_style))

            # Tiêu đề lớn
            title_style = ParagraphStyle('title', 
                fontSize=16, 
                alignment=TA_CENTER, 
                fontName='Vietnamese-Bold' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times-Bold', 
                spaceAfter=24)  # 24px margin-bottom
            title = f'PHIẾU LƯƠNG THÁNG {salary_dto.month}/{salary_dto.year}'
            story.append(Paragraph(title, title_style))

            # Bảng thông tin nhân viên
            info_data = [
                ["Mã nhân viên:", str(salary_dto.employee_code), "Ngày vào làm việc:", self.format_date(salary_dto.entry_date)],
                ["Họ và tên", str(salary_dto.employee_fullname), "", ""],
                ["Chức danh:", str(salary_dto.employee_position), "", ""]
            ]
            info_table = Table(info_data, colWidths=[43.5*mm, 43.5*mm, 43.5*mm, 43.5*mm])
            info_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times New Roman'),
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
            # story.append(Spacer(1, 6))

            # I. Thông tin về ngày công - tạo header với border
            section1_header_style = ParagraphStyle('section1_header', 
                fontSize=11, 
                textColor=colors.white, 
                fontName='Vietnamese-Bold' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times-Bold')
            
            section1_header_para = Paragraph('I. THÔNG TIN VỀ NGÀY CÔNG', section1_header_style)
            section1_header_table = Table([[section1_header_para]], colWidths=[174*mm])
            section1_header_table.setStyle(TableStyle([
                ('LINEABOVE', (0,0), (-1,0), 1, colors.black),  # Top border
                ('LINEBELOW', (0,-1), (-1,-1), 0, colors.black),  # No bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('BACKGROUND', (0,0), (-1,-1), colors.Color(0, 0.69, 0.31)),  # #00b050
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(section1_header_table)
            
            work_data = [
                ["Tổng công tiêu chuẩn:", self.format_currency(salary_dto.standard_labor)],
                ["Tổng ngày công thực tế tính lương:", self.format_currency(salary_dto.actual_work_days)]
            ]
            work_table = Table(work_data, colWidths=[130*mm, 44*mm])
            work_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times New Roman'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('LINEABOVE', (0,0), (-1,0), 1, colors.black),  # Top border
                ('LINEBELOW', (0,-1), (-1,-1), 0, colors.black),  # No bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BACKGROUND', (0,0), (-1,-1), colors.white),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('TOPPADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(work_table)

            # II. Tổng thu nhập - tạo header với border và số tiền
            section2_title_style = ParagraphStyle('section2_title', 
                fontSize=11, 
                textColor=colors.white, 
                fontName='Vietnamese-Bold' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times-Bold')
            
            section2_value_style = ParagraphStyle('section2_value', 
                fontSize=11, 
                textColor=colors.white, 
                alignment=TA_RIGHT,
                fontName='Vietnamese-Bold' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times-Bold')
            
            section2_title_para = Paragraph('II. TỔNG THU NHẬP', section2_title_style)
            section2_value_para = Paragraph(self.format_currency(salary_dto.total_salary), section2_value_style)
            
            section2_header_data = [[section2_title_para, section2_value_para]]
            section2_header_table = Table(section2_header_data, colWidths=[130*mm, 44*mm])
            section2_header_table.setStyle(TableStyle([
                ('ALIGN', (0,0), (0,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('LINEABOVE', (0,0), (-1,0), 0, colors.black),  # No top border - liền với section trước
                ('LINEBELOW', (0,-1), (-1,-1), 0, colors.black),  # No bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BACKGROUND', (0,0), (-1,-1), colors.Color(0, 0.69, 0.31)),  # #00b050
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(section2_header_table)
            # Tạo header với font bold cho bảng thu nhập
            header_bold_style = ParagraphStyle('header_bold', 
                fontSize=10, 
                fontName='Vietnamese-Bold' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times-Bold',
                alignment=TA_CENTER)
            
            tieu_chuan_para = Paragraph('Tiêu chuẩn', header_bold_style)
            thuc_te_para = Paragraph('Thực tế', header_bold_style)
            
            income_data = [
                ["", tieu_chuan_para, thuc_te_para],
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
                ('FONTNAME', (0,0), (-1,-1), 'Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times New Roman'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (1,1), (-1,-1), 'RIGHT'),
                ('ALIGN', (0,0), (-1,0), 'CENTER'),
                ('BACKGROUND', (0,0), (-1,0), colors.Color(0.89, 0.94, 0.85)),  # #e2efd9
                ('LINEABOVE', (0,0), (-1,0), 0, colors.black),  # No top border
                ('LINEBELOW', (0,-1), (-1,-1), 0, colors.black),  # No bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('TOPPADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(income_table)

            # III. Các khoản trừ theo quy định - tạo header với border
            section3_header_style = ParagraphStyle('section3_header', 
                fontSize=11, 
                textColor=colors.white, 
                fontName='Vietnamese-Bold' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times-Bold')
            
            section3_header_para = Paragraph('III. CÁC KHOẢN TRỪ THEO QUY ĐỊNH', section3_header_style)
            section3_header_table = Table([[section3_header_para]], colWidths=[174*mm])
            section3_header_table.setStyle(TableStyle([
                ('LINEABOVE', (0,0), (-1,0), 0, colors.black),  # No top border - liền với section trước
                ('LINEBELOW', (0,-1), (-1,-1), 0, colors.black),  # No bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('BACKGROUND', (0,0), (-1,-1), colors.Color(0, 0.69, 0.31)),  # #00b050
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(section3_header_table)
            
            deduction_data = [
                ["1. BHXH (10.5%) và CĐ phí (1%) theo lương cơ bản", self.format_currency(salary_dto.bhxh_amount)],
                ["2. Thuế TNCN", self.format_currency(salary_dto.tncn_tax)],
                ["3. Khấu trừ tạm ứng", self.format_currency(salary_dto.advance_deduction)],
                ["4. Các khoản truy thu khác (Tạm ứng)", self.format_currency(salary_dto.other_recoveries)]
            ]
            deduction_table = Table(deduction_data, colWidths=[130*mm, 44*mm])
            deduction_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times New Roman'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (0,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('LINEABOVE', (0,0), (-1,0), 0, colors.black),  # No top border
                ('LINEBELOW', (0,-1), (-1,-1), 0, colors.black),  # No bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BACKGROUND', (0,0), (-1,-1), colors.white),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                ('TOPPADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(deduction_table)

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
                fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times New Roman')
            
            # Tạo bảng với Paragraph để render HTML
            title_para = Paragraph('IV. THU NHẬP THỰC LĨNH (II-III)', ParagraphStyle('final_title', fontSize=12, textColor=colors.white, fontName='Vietnamese-Bold' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times-Bold'))
            value_para = Paragraph('<font color="#ffff00"><b>{}</b></font>'.format(self.format_currency(salary_dto.net_salary)), ParagraphStyle('final_value', fontSize=12, alignment=TA_RIGHT, fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times New Roman'))
            
            final_data = [[title_para, value_para]]
            final_table = Table(final_data, colWidths=[130*mm, 44*mm])
            final_table.setStyle(TableStyle([
                ('ALIGN', (0,0), (0,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('LINEABOVE', (0,0), (-1,0), 0, colors.black),  # No top border
                ('LINEBELOW', (0,-1), (-1,-1), 1, colors.black),  # Bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.black),
                ('BACKGROUND', (0,0), (-1,-1), colors.Color(0, 0.69, 0.31)),  # #00b050
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(final_table)

            # Chú thích cuối trang với border - liền với section trước
            note = (
                'Mọi thắc mắc Anh/chị vui lòng liên hệ Ms Hoàng Thị Hương – Tel: 0982359689 – Email: '
                '<a href="mailto:huong.ht@cpgvella.com.vn"><font color="#0000ff">huong.ht@cpgvella.com.vn</font></a>.<br/>'
                '<i>CBNV có trách nhiệm bảo mật phần lương chi tiết của mình. Trường hợp tiết lộ cho bên thứ 3 hoặc cố tình tìm hiểu lương của người khác sẽ bị xử lý kỷ luật như trường hợp tiết lộ bí mật kinh doanh của Công ty./.</i>'
            )
            
            # Tạo bảng cho note để có border
            note_style = ParagraphStyle('note', 
                fontSize=9, 
                leading=12, 
                fontName='Vietnamese' if 'Vietnamese' in pdfmetrics.getRegisteredFontNames() else 'Times New Roman', 
                textColor=colors.black,
                leftIndent=6,
                rightIndent=6,
                spaceBefore=6,
                spaceAfter=6)
            
            note_para = Paragraph(note, note_style)
            note_table = Table([[note_para]], colWidths=[174*mm])
            note_table.setStyle(TableStyle([
                ('GRID', (0,0), (-1,-1), 1, colors.black),  # Border bên ngoài
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('LEFTPADDING', (0,0), (-1,-1), 8),
                ('RIGHTPADDING', (0,0), (-1,-1), 8),
                ('TOPPADDING', (0,0), (-1,-1), 8),
                ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ]))
            story.append(note_table)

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
    

    @staticmethod
    def save_payslip(folder_path:str, second_foder_name:str, payslips: List[tuple]) -> bool:
        """Save payslip to file"""
        try:
            for paylip in payslips:
                filename, filecontent = paylip
                file_path = f"{folder_path}/{second_foder_name}/{filename}"
                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                with open(file_path, 'wb') as f:
                    f.write(filecontent)

            return True
        except Exception as e:
            print(f"Error saving payslip: {e}")
            return False 