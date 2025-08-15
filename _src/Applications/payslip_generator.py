import os
from tkinter import messagebox
from Applications.log_writer import logger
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
import tempfile
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from Applications.appconfig_helper import read_userconfig
from Models.appconfig_dto import SalaryTemplateDTO
from Models.constants import PdfTemplate
# Đăng ký font Times New Roman và Times New Roman Bold
pdfmetrics.registerFont(TTFont('TimesNewRoman', 'C:/Windows/Fonts/times.ttf'))
pdfmetrics.registerFont(TTFont('TimesNewRoman-Bold', 'C:/Windows/Fonts/timesbd.ttf'))
pdfmetrics.registerFont(TTFont('TimesNewRoman-Italic', 'C:/Windows/Fonts/timesi.ttf'))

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
            
        except Exception as e:
            logger.error(f"Không thể đăng ký font: {e}")
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles for Vietnamese text"""
        # Title style
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=18,
            spaceAfter=20,
            alignment=TA_CENTER,
            fontName='TimesNewRoman-Bold'
        )
        
        # Header style
        self.header_style = ParagraphStyle(
            'CustomHeader',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceAfter=10,
            fontName='TimesNewRoman-Bold'
        )
        
        # Normal text style
        self.normal_style = ParagraphStyle(
            'CustomNormal',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6,
            fontName='TimesNewRoman'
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
    
    def format_number(self, value: float) -> str:
        """Format number values"""
        if value is None or value == 0:
            return "0"
    
        if str(value).lower() == 'nan' or (isinstance(value, float) and math.isnan(value)):
            return "0"
    
        try:
            number = float(value)
            if number.is_integer():
                return f"{int(number):,}".replace(",", ".")
            else:
                return f"{number:,.1f}".replace(",", ".")
        except (ValueError, TypeError):
            return "0"

    def format_date(self, date_str: str) -> str:
        """Format date string"""
        if not date_str or str(date_str).lower() == "nan":
            return ""
        return str(date_str)
    
    def create_pdf(self, salary_dto: SalaryDTO, pdf_template: SalaryTemplateDTO) -> bytes:
        """Create PDF payslip using ReportLab, layout giống mẫu ảnh"""
        
        
        if not pdf_template:
            pdf_template = SalaryTemplateDTO(
                tieu_de=SalaryTemplateDTO.Header(
                    kinh_gui= PdfTemplate.KINH_GUI,
                    thong_bao=PdfTemplate.THONG_BAO,
                    phieu_luong=PdfTemplate.TIEU_DE,
                    ma_nhan_vien=PdfTemplate.MA_NHAN_VIEN,
                    ho_va_ten=PdfTemplate.HO_VA_TEN,
                    ngay_vao=PdfTemplate.NGAY_VAO,
                    chuc_danh=PdfTemplate.CHUC_DANH,
                ),
                thong_tin_ngay_cong=SalaryTemplateDTO.Workday(
                    thong_tin_ngay_cong=PdfTemplate.THONG_TIN_NGAY_CONG,
                    tong_cong_tieu_chuan=PdfTemplate.TONG_CONG_TIEU_CHUAN,
                    tong_ngay_cong_thuc_te_tinh_luong=PdfTemplate.TONG_NGAY_CONG_THUC_TE_TINH_LUONG,
                    tong_ngay_nghi_khong_huong_luong=PdfTemplate.TONG_NGAY_NGHI_KHONG_HUONG_LUONG
                ),
                tong_thu_nhap=SalaryTemplateDTO.Salary(
                    tong_thu_nhap=PdfTemplate.TONG_THU_NHAP,
                    tieu_chuan= PdfTemplate.TIEU_CHUAN,
                    thuc_te=PdfTemplate.THUC_TE,
                    luong_co_ban=PdfTemplate.LUONG_CO_BAN,
                    thuong_hieu_cong_viec=PdfTemplate.THUONG_HIEU_CONG_VIEC,
                    phu_cap_dac_thu_cong_viec=PdfTemplate.PHU_CAP_DAC_THU_CONG_VIEC,
                    ho_tro_an_ca=PdfTemplate.HO_TRO_AN_CA,
                    tien_an=PdfTemplate.TIEN_AN,
                    ho_tro_gui_xe=PdfTemplate.HO_TRO_GUI_XE,
                    tien_gui_xe=PdfTemplate.TIEN_GUI_XE,
                    phuc_loi=PdfTemplate.PHUC_LOI,
                    cac_khoan_khac=PdfTemplate.CAC_KHOAN_KHAC
                ),
                cac_khoan_tru=SalaryTemplateDTO.Deduction(
                    cac_khoan_tru_theo_quy_dinh=PdfTemplate.CAC_KHOAN_TRU,
                    bhxh_va_cd_phi=PdfTemplate.BHXH_VA_CD_PHI,
                    thue_tncn=PdfTemplate.THUE_TNCN,
                    khau_tru_tam_ung=PdfTemplate.KHAU_TRU_TAM_UNG,
                    cac_khoan_truy_thu=PdfTemplate.CAC_KHOAN_TRUY_THU_KHAC
                ),
                thu_nhap_thuc_linh=PdfTemplate.THU_NHAP_THUC_LINH,
                note=PdfTemplate.LUU_Y
                )
              
        pdf_header = pdf_template.tieu_de
        pdf_workday = pdf_template.thong_tin_ngay_cong
        pdf_salary = pdf_template.tong_thu_nhap
        pdf_deduction = pdf_template.cac_khoan_tru
        pdf_netincome = pdf_template.thu_nhap_thuc_linh
        pdf_note = pdf_template.note

        with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as tmp_file:
            tmp_path = tmp_file.name

        try:
            doc = SimpleDocTemplate(tmp_path, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=12*mm, bottomMargin=12*mm)
            story = []
            
            registerFontFamily(
                'TimesNewRoman',
                normal='TimesNewRoman',
                bold='TimesNewRoman-Bold',
                italic='TimesNewRoman-Italic',
                boldItalic='TimesNewRoman-BoldItalic'
            )

            greeting_style = ParagraphStyle('greeting', 
                fontSize=11, 
                leading=15, 
                fontName='TimesNewRoman-Bold', 
                spaceAfter=4)
            greeting = Paragraph(f'{pdf_header.kinh_gui} {salary_dto.employee_fullname},', greeting_style)
            story.append(greeting)
            
            header_style = ParagraphStyle('header', 
                fontSize=11, 
                leading=15, 
                fontName='TimesNewRoman', 
                spaceAfter=8)
            header_text = pdf_header.thong_bao.replace( "@month@",'<b>tháng {}/{}</b>'.format(salary_dto.month, salary_dto.year))
            story.append(Paragraph(header_text, header_style))

            # Tiêu đề lớn
            title_style = ParagraphStyle('title', 
                fontSize=16, 
                alignment=TA_CENTER, 
                fontName='TimesNewRoman-Bold', 
                spaceAfter=24)  # 24px margin-bottom
            title = f'{pdf_header.phieu_luong} {salary_dto.month}/{salary_dto.year}'
            story.append(Paragraph(title, title_style))

            # Bảng thông tin nhân viên
            info_data = [
                [f"{pdf_header.ma_nhan_vien}", str(salary_dto.employee_code), f"{pdf_header.ngay_vao}", self.format_date(salary_dto.entry_date)],
                [f"{pdf_header.ho_va_ten}", str(salary_dto.employee_fullname), "", ""],
                [f"{pdf_header.chuc_danh}", str(salary_dto.employee_position), "", ""]
            ]
            info_table = Table(info_data, colWidths=[43.5*mm, 43.5*mm, 43.5*mm, 43.5*mm])
            info_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'TimesNewRoman'),
                ('FONTNAME', (1,2), (1,2), 'TimesNewRoman-Bold'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('ALIGN', (3,0), (3,0), 'CENTER'),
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
                fontName='TimesNewRoman-Bold')
            
            section1_header_para = Paragraph(f"{pdf_workday.thong_tin_ngay_cong}", section1_header_style)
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
                [f"{pdf_workday.tong_cong_tieu_chuan}", self.format_number(salary_dto.standard_labor)],
                [f"{pdf_workday.tong_ngay_cong_thuc_te_tinh_luong}", self.format_number(salary_dto.actual_labor)],
                [f"{pdf_workday.tong_ngay_nghi_khong_huong_luong}", self.format_number(salary_dto.total_unpaid_leave_days)],
            ]
            work_table = Table(work_data, colWidths=[130*mm, 44*mm])
            work_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (2,1), 'TimesNewRoman-Bold'),
                ('FONTNAME', (0,2), (2,2), 'TimesNewRoman'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'CENTER'),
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
                fontName='TimesNewRoman-Bold')
            
            section2_value_style = ParagraphStyle('section2_value', 
                fontSize=11, 
                textColor=colors.white, 
                alignment=TA_RIGHT,
                fontName='TimesNewRoman-Bold')
            
            section2_title_para = Paragraph(f"{pdf_salary.tong_thu_nhap}", section2_title_style)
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
                fontName='TimesNewRoman-Bold',
                alignment=TA_CENTER)
            
            tieu_chuan_para = Paragraph(f"{pdf_salary.tieu_chuan}", header_bold_style)
            thuc_te_para = Paragraph(f"{pdf_salary.thuc_te}", header_bold_style)
            
            income_data = [
                ["", tieu_chuan_para, thuc_te_para],
                [f"{pdf_salary.luong_co_ban}", self.format_currency(salary_dto.standard_basic_salary), self.format_currency(salary_dto.actual_basic_salary)],
                [f"{pdf_salary.thuong_hieu_cong_viec}", self.format_currency(salary_dto.standard_work_efficiency_score), self.format_currency(salary_dto.actual_work_efficiency_score)],
                [f"{pdf_salary.phu_cap_dac_thu_cong_viec}", self.format_currency(salary_dto.standard_allowance), self.format_currency(salary_dto.actual_allowance)],
                [f"{pdf_salary.ho_tro_an_ca}", f"{pdf_salary.tien_an}", self.format_currency(salary_dto.meal_support)],
                [f"{pdf_salary.ho_tro_gui_xe}", f"{pdf_salary.tien_gui_xe}", self.format_currency(salary_dto.parking_support)],
                [f"{pdf_salary.phuc_loi}", "", self.format_currency(salary_dto.welfare)],
                [f"{pdf_salary.cac_khoan_khac}", "", self.format_currency(salary_dto.other_amounts)]
            ]
            income_table = Table(income_data, colWidths=[86*mm, 44*mm, 44*mm])
            income_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'TimesNewRoman'),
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
                fontName='TimesNewRoman-Bold')
            
            section3_value_style = ParagraphStyle('section3_value', 
                fontSize=11, 
                textColor=colors.white, 
                alignment=TA_RIGHT,
                fontName='TimesNewRoman-Bold')
            
            section3_header_para = Paragraph(f"{pdf_deduction.cac_khoan_tru_theo_quy_dinh}", section3_header_style)
            section3_value_para = Paragraph(self.format_currency(salary_dto.total_deduction), section3_value_style)
            
            section3_header_table = Table([[section3_header_para,section3_value_para]], colWidths=[130*mm, 44*mm])
            section3_header_table.setStyle(TableStyle([
                ('ALIGN', (0,0), (0,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('LINEABOVE', (0,0), (-1,0), 0, colors.black),  # No top border - liền với section trước
                ('LINEBELOW', (0,-1), (-1,-1), 1, colors.black),  # Bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.black),  # Inner grid mỏng hơn để đồng nhất
                ('BACKGROUND', (0,0), (-1,-1), colors.Color(0, 0.69, 0.31)),  # #00b050
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(section3_header_table)
            
            deduction_data = [
                [f"{pdf_deduction.bhxh_va_cd_phi}", self.format_currency(salary_dto.bhxh_amount)],
                [f"{pdf_deduction.thue_tncn}", self.format_currency(salary_dto.tncn_tax)],
                [f"{pdf_deduction.khau_tru_tam_ung}", self.format_currency(salary_dto.advance_deduction)],
                [f"{pdf_deduction.cac_khoan_truy_thu}", self.format_currency(salary_dto.other_recoveries)]
            ]
            deduction_table = Table(deduction_data, colWidths=[130*mm, 44*mm])
            deduction_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'TimesNewRoman'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (0,-1), 'LEFT'),
                ('ALIGN', (1,0), (1,-1), 'RIGHT'),
                ('LINEABOVE', (0,0), (-1,0), 0, colors.black),  # No top border
                ('LINEBELOW', (0,-1), (-1,-1), 1, colors.black),  # Bottom border
                ('LINEBEFORE', (0,0), (0,-1), 1, colors.black),  # Left border
                ('LINEAFTER', (-1,0), (-1,-1), 1, colors.black),  # Right border
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.black),  # Inner grid mỏng hơn để đồng nhất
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
                fontName='TimesNewRoman-Bold')
            
            # Tạo bảng với Paragraph để render HTML
            title_para = Paragraph(f"{pdf_netincome}", ParagraphStyle('final_title', fontSize=12, textColor=colors.white, fontName='TimesNewRoman-Bold'))
            value_para = Paragraph('<font color="#ffff00"><b>{}</b></font>'.format(self.format_currency(salary_dto.net_salary)), ParagraphStyle('final_value', fontSize=12, alignment=TA_RIGHT, fontName='TimesNewRoman-Bold'))
            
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

            #Cắt chuỗi lưu ý thành một mảng
            notes = PdfTemplate.extract_backtick_strings(pdf_note)
            # Chú thích cuối trang với border - liền với section trước
            note = (
                f'<i>{notes[0]}<br/>'
                f'{notes[1]}</i>'
                f'<i><br/>{notes[2]}</i>'
                f'<i><a href="mailto:huong.ht@capella.com.vn"><font color="#0000ff">{notes[3]}</font></a></i>.<br/>'
                f'<i>{notes[4]}</i>'
            )
            
            # Tạo bảng cho note để có border
            note_style = ParagraphStyle('note', 
                fontSize=9, 
                leading=12, 
                fontName='TimesNewRoman', 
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
            logger.error(f"Lỗi khi thêm mật khẩu: {e}")
            return pdf_content  # Trả về PDF gốc nếu có lỗi
    
    def generate_pdf(self, salary_dto: SalaryDTO, pdf_template: SalaryTemplateDTO, use_password: bool = True) -> bytes:
        """Generate PDF payslip với tùy chọn mật khẩu"""
        pdf_content = self.create_pdf(salary_dto, pdf_template)
        
        if use_password and salary_dto.CCCD:
            # Sử dụng CCCD làm mật khẩu
            password = str(salary_dto.CCCD).strip()
            if password:
                return self.add_password_to_pdf(pdf_content, password)
        
        return pdf_content
    
    def generate_payslips(self, salary_dtos: List[SalaryDTO], folder_path:str, use_password: bool = True) -> List[tuple]:
        """Generate multiple payslips với tùy chọn mật khẩu"""
        results = []

        #Đọc cấu hình tiêu đề pdf từ file config
        isVerify, userconfig = read_userconfig(folder_path)
        if not isVerify:
            messagebox.showwarning("Cấu hình nguy hiểm", "File cấu hình userconfig.json chứa ký tự đặc biệt và từ khóa nguy hiểm. Vui lòng báo lại quản trị viên.")
            return
        pdf_template = userconfig.cau_hinh_pdf if userconfig else None

        for salary_dto in salary_dtos:
            try:
                pdf_content = self.generate_pdf(salary_dto, pdf_template, use_password)
                # Format: TBL202507_Nguyễn Văn A.pdf
                filename = f"{salary_dto.file_subject}_{salary_dto.employee_fullname}.pdf"
                results.append((filename, pdf_content))
            except Exception as e:
                logger.error(f"Lỗi tạo phiếu lương cho {salary_dto.employee_code}: {e}")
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
            logger.error(f"Lỗi lưu payslip: {e}")
            return False 