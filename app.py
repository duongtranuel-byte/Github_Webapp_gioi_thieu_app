import streamlit as st
from streamlit_option_menu import option_menu
import base64
import os

# --- CẤU HÌNH TRANG ---
st.set_page_config(
    page_title="Trần Thùy Dương - Portfolio",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- THÔNG TIN CÁ NHÂN (Dễ dàng tùy chỉnh tại đây) ---
INFO = {
    "name": "Trần Thùy Dương",
    "title": "Kỹ thuật viên chuyên nghiệp (KTV)",
    "subtitle": "Kỹ Thuật Viên Vận Hành & Bảo Trì Hệ Thống",
    "tagline": "⚡ Tối ưu hóa quy trình | Vận hành an toàn | Giải quyết sự cố hiệu quả",
    "avatar_path": "assets/avatar.jpg",
    "cv_path": None, # Thêm đường dẫn file PDF nếu có, ví dụ: "assets/CV_TranThuyDuong.pdf"
    "about_me": (
        "Chào bạn! Tôi là Trần Thùy Dương, một Kỹ thuật viên (KTV) tận tâm và giàu nhiệt huyết. "
        "Với nền tảng kỹ thuật vững chắc và tư duy phân tích nhạy bén, tôi luôn định hướng bản thân trở thành người đồng hành tin cậy "
        "trong việc đảm bảo sự vận hành ổn định, an toàn và hiệu quả của hệ thống máy móc, thiết bị kỹ thuật.\n\n"
        "Tôi đặc biệt chú trọng đến sự cẩn thận, chính xác và tuân thủ nghiêm ngặt các tiêu chuẩn an toàn lao động. "
        "Đối với tôi, mỗi sự cố kỹ thuật là một thách thức thú vị để tìm ra giải pháp tối ưu và cải tiến liên tục quy trình vận hành."
    ),
    "email": "thuyduong.ktv@example.com",
    "phone": "+84 987 654 321",
    "address": "Quận Cầu Giấy, Hà Nội, Việt Nam",
    "socials": {
        "LinkedIn": "https://linkedin.com",
        "GitHub": "https://github.com",
        "Facebook": "https://facebook.com",
    },
    "skills": {
        "Kỹ thuật chuyên môn": [
            {"name": "Vận hành hệ thống thiết bị", "level": 90},
            {"name": "Bảo trì & Bảo dưỡng định kỳ", "level": 85},
            {"name": "Đọc hiểu bản vẽ kỹ thuật & Sơ đồ hệ thống", "level": 80},
            {"name": "Chẩn đoán lỗi & Giải quyết sự cố kỹ thuật", "level": 90},
        ],
        "Công cụ & Phần mềm": [
            {"name": "AutoCAD & Phần mềm mô phỏng kỹ thuật", "level": 75},
            {"name": "Công cụ đo lường & Thiết bị kiểm thử chuyên dụng", "level": 88},
            {"name": "Tin học văn phòng & Quản lý dữ liệu kỹ thuật", "level": 85},
        ],
        "Kỹ năng mềm": [
            {"name": "Giải quyết vấn đề nhanh & Độc lập", "level": 88},
            {"name": "Làm việc nhóm & Giao tiếp kỹ thuật hiệu quả", "level": 85},
            {"name": "Quản lý thời gian & Tổ chức công việc tốt", "level": 80},
        ]
    },
    "experience": [
        {
            "date": "06/2024 - Hiện tại",
            "role": "Kỹ Thuật Viên Vận Hành Chính",
            "company": "Công ty TNHH Giải Pháp Công Nghệ Toàn Cầu (GTS)",
            "desc": "Chịu trách nhiệm trực tiếp giám sát, vận hành hệ thống máy móc sản xuất tự động. Thực hiện bảo trì phòng ngừa định kỳ, xử lý nhanh các sự cố phát sinh để duy trì hiệu suất hoạt động đạt trên 98%. Đào tạo hướng dẫn an toàn và quy trình thao tác chuẩn (SOP) cho 5 kỹ thuật viên mới."
        },
        {
            "date": "09/2021 - 05/2024",
            "role": "Kỹ Thuật Viên Bảo Trì",
            "company": "Tập đoàn Công nghiệp Liên doanh ABC",
            "desc": "Thực hiện lắp đặt, đấu nối và hiệu chuẩn hệ thống đo lường điều khiển. Lập kế hoạch bảo dưỡng định kỳ hàng tháng cho nhà xưởng. Phát hiện và xử lý kịp thời hơn 50 sự cố thiết bị nghiêm trọng, góp phần giảm thiểu 15% thời gian dừng hoạt động của dây chuyền."
        }
    ],
    "education": [
        {
            "date": "2018 - 2021",
            "role": "Cử nhân Cao đẳng Kỹ thuật Công nghệ",
            "company": "Trường Cao đẳng Kỹ thuật Công nghệ Hà Nội",
            "desc": "Chuyên ngành: Công nghệ Kỹ thuật Điện - Điện tử. Tốt nghiệp loại Giỏi (GPA: 3.45/4.0). Đạt giải Khuyến khích cuộc thi Sáng tạo Khoa học Kỹ thuật cấp trường năm 2020."
        }
    ],
    "projects": [
        {
            "title": "⚡ Tối Ưu Hóa Quy Trình Bảo Trì Máy Móc",
            "desc": "Nghiên cứu cải tiến lịch trình bảo dưỡng định kỳ và ứng dụng công nghệ IoT giám sát nhiệt độ thiết bị. Kết quả giúp tăng tuổi thọ trung bình của linh kiện lên 20% và giảm chi phí thay thế phụ tùng hàng năm.",
            "tech": "IoT Sensors, Excel Analytics, Predictive Maintenance"
        },
        {
            "title": "🛠️ Lắp Đặt & Tích Hợp Hệ Thống Tự Động Hóa",
            "desc": "Tham gia thiết kế, lắp đặt tủ điện điều khiển trung tâm và lập trình bộ điều khiển PLC cho hệ thống xử lý nước thải nhà máy. Đảm bảo hệ thống vận hành đúng tiến độ và tiêu chuẩn chất lượng khắt khe.",
            "tech": "PLC Siemens, CAD Electrical, SCADA System"
        },
        {
            "title": "📋 Số Hóa Nhật Ký Kỹ Thuật & Sự Cố",
            "desc": "Xây dựng hệ thống bảng biểu trực quan trực tuyến để lưu trữ và phân tích dữ liệu sự cố thiết bị hàng ngày, thay thế cho sổ tay giấy cũ. Giúp toàn đội kỹ thuật truy xuất lịch sử sửa lỗi nhanh gấp 5 lần.",
            "tech": "Google Workspace, Apps Script, Streamlit Custom Dashboard"
        }
    ]
}

# --- CHUYỂN ĐỔI ẢNH ĐẠI DIỆN SANG BASE64 ---
def get_image_base64(path):
    if os.path.exists(path):
        with open(path, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    return ""

avatar_base64 = get_image_base64(INFO["avatar_path"])

# --- CUSTOM CSS (Giao diện hiện đại & Premium) ---
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Font chung */
    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    
    /* Ẩn các thành phần mặc định không cần thiết của Streamlit */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    /* Thiết kế khoảng cách trang */
    .block-container {{
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1100px;
    }}

    /* CSS cho Hero Section */
    .hero-container {{
        text-align: center;
        padding: 3rem 2rem;
        background: radial-gradient(circle at top right, rgba(2, 132, 199, 0.15), transparent 40%),
                    radial-gradient(circle at bottom left, rgba(56, 189, 248, 0.15), transparent 40%);
        border-radius: 20px;
        margin-bottom: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
    }}
    .avatar-wrapper {{
        display: flex;
        justify-content: center;
        margin-bottom: 1.5rem;
    }}
    .avatar-img {{
        width: 150px;
        height: 150px;
        border-radius: 50%;
        object-fit: cover;
        border: 4px solid #38bdf8;
        box-shadow: 0 8px 24px rgba(56, 189, 248, 0.3);
        transition: transform 0.5s ease;
    }}
    .avatar-img:hover {{
        transform: rotate(5deg) scale(1.05);
    }}
    .hero-name {{
        font-size: 2.8rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        background: linear-gradient(135deg, #0284c7, #38bdf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    .hero-title {{
        font-size: 1.4rem;
        color: var(--text-color);
        font-weight: 600;
        margin-bottom: 0.5rem;
    }}
    .hero-tagline {{
        font-size: 1rem;
        color: #94a3b8;
        margin-bottom: 1.5rem;
        font-style: italic;
    }}
    
    /* Thiết kế thẻ Card Glassmorphism */
    .card-glass {{
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 1.8rem;
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.02);
    }}
    .card-glass:hover {{
        transform: translateY(-5px);
        border-color: rgba(56, 189, 248, 0.3);
        box-shadow: 0 10px 25px rgba(56, 189, 248, 0.1);
    }}
    
    /* Thiết kế Timeline */
    .timeline {{
        border-left: 3px solid #38bdf8;
        padding-left: 25px;
        margin-left: 15px;
        position: relative;
    }}
    .timeline-item {{
        position: relative;
        margin-bottom: 2rem;
    }}
    .timeline-item::after {{
        content: '';
        position: absolute;
        width: 14px;
        height: 14px;
        left: -34px;
        top: 6px;
        background-color: #0f172a;
        border: 3px solid #38bdf8;
        border-radius: 50%;
        transition: all 0.3s ease;
    }}
    .timeline-item:hover::after {{
        background-color: #38bdf8;
        transform: scale(1.2);
    }}
    .timeline-date {{
        font-weight: 700;
        color: #38bdf8;
        font-size: 0.9rem;
        margin-bottom: 0.3rem;
    }}
    .timeline-title {{
        font-size: 1.15rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }}
    .timeline-company {{
        font-style: italic;
        color: #94a3b8;
        font-size: 0.95rem;
        margin-bottom: 0.7rem;
    }}
    .timeline-description {{
        font-size: 0.95rem;
        line-height: 1.6;
    }}
    
    /* Contact link styling */
    .contact-badge {{
        display: inline-flex;
        align-items: center;
        padding: 0.6rem 1rem;
        background: rgba(56, 189, 248, 0.08);
        border: 1px solid rgba(56, 189, 248, 0.2);
        border-radius: 30px;
        color: #38bdf8;
        margin-right: 0.8rem;
        margin-bottom: 0.8rem;
        text-decoration: none;
        font-size: 0.9rem;
        transition: all 0.3s ease;
    }}
    .contact-badge:hover {{
        background: #38bdf8;
        color: #ffffff !important;
        transform: translateY(-2px);
    }}

    /* CSS cho Kỹ năng / Badges */
    .skill-category-title {{
        font-weight: 700;
        color: #0284c7;
        margin-bottom: 1rem;
        border-left: 4px solid #0284c7;
        padding-left: 10px;
    }}
</style>
""", unsafe_allow_html=True)

# --- MENU ĐIỀU HƯỚNG NGANG ---
selected = option_menu(
    menu_title=None,
    options=["Trang chủ", "Kỹ năng", "Dự án", "Kinh nghiệm", "Liên hệ"],
    icons=["house", "cpu", "briefcase", "clock-history", "envelope"],
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "transparent", "margin-bottom": "2rem"},
        "icon": {"color": "#38bdf8", "font-size": "16px"}, 
        "nav-link": {"font-size": "15px", "text-align": "center", "margin":"0px", "font-weight": "500", "border-radius": "8px", "padding": "10px 15px"},
        "nav-link-selected": {"background-color": "#0284c7", "font-weight": "600"},
    }
)

# --- CÁC HÀM HIỂN THỊ TỪNG TRANG ---

def show_home():
    # Hero section
    avatar_html = ""
    if avatar_base64:
        avatar_html = f'<img src="data:image/jpeg;base64,{avatar_base64}" class="avatar-img" alt="{INFO["name"]}">'
    else:
        # Placeholder nếu không tải được ảnh
        avatar_html = '<div class="avatar-img" style="background:#0284c7; display:flex; align-items:center; justify-content:center; color:#fff; font-size:3rem; font-weight:bold;">TD</div>'

    st.markdown(f"""
    <div class="hero-container">
        <div class="avatar-wrapper">
            {avatar_html}
        </div>
        <div class="hero-name">{INFO["name"]}</div>
        <div class="hero-title">{INFO["subtitle"]}</div>
        <div class="hero-tagline">{INFO["tagline"]}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # About me
    st.markdown("### 👨‍💼 Giới thiệu")
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.write(INFO["about_me"])
        st.write("")
        
        # Tạo CV download button nếu có file CV
        if INFO["cv_path"] and os.path.exists(INFO["cv_path"]):
            with open(INFO["cv_path"], "rb") as f:
                pdf_data = f.read()
            st.download_button(
                label="📥 Tải xuống Hồ sơ Năng lực (CV)",
                data=pdf_data,
                file_name="CV_TranThuyDuong.pdf",
                mime="application/pdf",
            )
        else:
            # Placeholder/Nút hành động liên hệ
            st.button("📄 Tải xuống Hồ sơ Năng lực (Sắp có)", disabled=True)
            
    with col2:
        # Thông tin nhanh dưới dạng Glassmorphic card
        st.markdown(f"""
        <div class="card-glass" style="margin-top:0;">
            <h4 style="margin-top:0; color:#38bdf8;">📌 Thông tin nhanh</h4>
            <p><strong>📍 Địa điểm:</strong> {INFO["address"]}</p>
            <p><strong>💼 Vị trí:</strong> {INFO["title"]}</p>
            <p><strong>✉️ Email:</strong> {INFO["email"]}</p>
            <p><strong>📞 Điện thoại:</strong> {INFO["phone"]}</p>
        </div>
        """, unsafe_allow_html=True)


def show_skills():
    st.markdown("### 🛠️ Kỹ năng & Năng lực")
    st.write("Dưới đây là các kỹ năng chuyên môn, công cụ làm việc và năng lực cốt lõi mà tôi đã tích lũy và phát triển trong quá trình làm việc thực tế:")
    st.write("")
    
    col1, col2 = st.columns(2)
    
    categories = list(INFO["skills"].keys())
    
    with col1:
        # Category 1: Kỹ thuật chuyên môn
        st.markdown(f'<div class="skill-category-title">{categories[0]}</div>', unsafe_allow_html=True)
        for skill in INFO["skills"][categories[0]]:
            st.write(f"**{skill['name']}**")
            st.progress(skill['level'] / 100)
            
    with col2:
        # Category 2: Công cụ & Phần mềm
        st.markdown(f'<div class="skill-category-title">{categories[1]}</div>', unsafe_allow_html=True)
        for skill in INFO["skills"][categories[1]]:
            st.write(f"**{skill['name']}**")
            st.progress(skill['level'] / 100)
            
    st.write("")
    st.markdown("---")
    st.write("")
    
    # Category 3: Kỹ năng mềm (Full width hoặc chia cột nhỏ hơn)
    st.markdown(f'<div class="skill-category-title">{categories[2]}</div>', unsafe_allow_html=True)
    cols = st.columns(len(INFO["skills"][categories[2]]))
    for i, skill in enumerate(INFO["skills"][categories[2]]):
        with cols[i]:
            st.markdown(f"""
            <div class="card-glass" style="text-align:center; padding:1.2rem;">
                <h5 style="margin:0 0 0.5rem 0; color:#38bdf8;">{skill['name']}</h5>
                <span style="font-size:1.8rem; font-weight:800; color:#0284c7;">{skill['level']}%</span>
            </div>
            """, unsafe_allow_html=True)


def show_projects():
    st.markdown("### 🚀 Dự án nổi bật")
    st.write("Những dự án và hoạt động cải tiến kỹ thuật tiêu biểu tôi từng tham gia thiết kế, triển khai hoặc tối ưu hóa:")
    st.write("")
    
    for proj in INFO["projects"]:
        st.markdown(f"""
        <div class="card-glass">
            <h4 style="margin-top:0; color:#38bdf8; font-weight:700;">{proj['title']}</h4>
            <p class="timeline-description" style="margin-bottom:1rem;">{proj['desc']}</p>
            <div style="display:flex; flex-wrap:wrap; gap:0.5rem;">
                {" ".join([f'<span style="background:rgba(2, 132, 199, 0.1); border:1px solid rgba(2, 132, 199, 0.3); border-radius:15px; padding:0.25rem 0.75rem; font-size:0.8rem; color:#38bdf8; font-weight:600;">{t.strip()}</span>' for t in proj['tech'].split(',')])}
            </div>
        </div>
        """, unsafe_allow_html=True)


def show_experience():
    st.markdown("### ⏳ Kinh nghiệm & Học vấn")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="skill-category-title">💼 Kinh nghiệm làm việc</div>', unsafe_allow_html=True)
        st.write("")
        # Timeline kinh nghiệm
        timeline_html = '<div class="timeline">'
        for exp in INFO["experience"]:
            timeline_html += f"""
            <div class="timeline-item">
                <div class="timeline-date">{exp['date']}</div>
                <div class="timeline-title">{exp['role']}</div>
                <div class="timeline-company">{exp['company']}</div>
                <div class="timeline-description">{exp['desc']}</div>
            </div>
            """
        timeline_html += '</div>'
        st.markdown(timeline_html, unsafe_allow_html=True)
        
    with col2:
        st.markdown('<div class="skill-category-title">🎓 Trình độ học vấn</div>', unsafe_allow_html=True)
        st.write("")
        # Timeline học vấn
        timeline_html = '<div class="timeline">'
        for edu in INFO["education"]:
            timeline_html += f"""
            <div class="timeline-item">
                <div class="timeline-date">{edu['date']}</div>
                <div class="timeline-title">{edu['role']}</div>
                <div class="timeline-company">{edu['company']}</div>
                <div class="timeline-description">{edu['desc']}</div>
            </div>
            """
        timeline_html += '</div>'
        st.markdown(timeline_html, unsafe_allow_html=True)


def show_contact():
    st.markdown("### ✉️ Liên hệ với tôi")
    st.write("Bạn có câu hỏi, đề xuất hợp tác hay cơ hội việc làm? Đừng ngần ngại liên hệ hoặc để lại lời nhắn cho tôi.")
    st.write("")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("#### 📞 Thông tin kết nối")
        st.write("Hãy kết nối với tôi qua mạng xã hội hoặc thông tin trực tiếp dưới đây:")
        st.write("")
        
        st.markdown(f"""
        <p><strong>📍 Địa chỉ:</strong> {INFO["address"]}</p>
        <p><strong>📞 Điện thoại:</strong> {INFO["phone"]}</p>
        <p><strong>✉️ Email:</strong> {INFO["email"]}</p>
        """, unsafe_allow_html=True)
        
        st.write("")
        # Các nút liên kết mạng xã hội
        social_html = ""
        for platform, url in INFO["socials"].items():
            social_html += f'<a href="{url}" target="_blank" class="contact-badge">{platform}</a>'
        st.markdown(social_html, unsafe_allow_html=True)
        
    with col2:
        st.markdown("#### ✉️ Gửi lời nhắn")
        # Form liên hệ cơ bản trong Streamlit
        with st.form("contact_form"):
            name = st.text_input("Họ & Tên của bạn", placeholder="Nhập họ và tên...")
            email = st.text_input("Địa chỉ Email", placeholder="Nhập email...")
            message = st.text_area("Nội dung lời nhắn", placeholder="Nhập lời nhắn gửi đến Dương...")
            submitted = st.form_submit_button("Gửi lời nhắn 🚀")
            
            if submitted:
                if name and email and message:
                    st.success("Cảm ơn bạn! Lời nhắn đã được gửi thành công. Tôi sẽ phản hồi sớm nhất có thể.")
                else:
                    st.error("Vui lòng điền đầy đủ tất cả các trường thông tin.")


# --- ĐIỀU HƯỚNG TRANG ---
if selected == "Trang chủ":
    show_home()
elif selected == "Kỹ năng":
    show_skills()
elif selected == "Dự án":
    show_projects()
elif selected == "Kinh nghiệm":
    show_experience()
elif selected == "Liên hệ":
    show_contact()
