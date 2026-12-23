import streamlit as st
from pathlib import Path
import time

# Cấu hình trang
st.set_page_config(
    page_title="Thông báo chuyển hướng",
    page_icon="🔔",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Email liên hệ cố định
CONTACT_EMAIL = "tranthienphatle@gmail.com"

# Đường dẫn file txt cùng cấp thư mục
DOMAIN_FILE = Path(__file__).parent / "new_domain.txt"


def read_new_domain():
    """Đọc domain mới từ file new_domain.txt"""
    if not DOMAIN_FILE.exists():
        return None
    try:
        content = DOMAIN_FILE.read_text(encoding="utf-8").strip()
        # Lấy dòng đầu tiên không rỗng
        for line in content.splitlines():
            line = line.strip()
            if line:
                return line
        return None
    except Exception:
        return None


def normalize_url(domain: str) -> str:
    """Đảm bảo URL có scheme http/https"""
    if not domain:
        return ""
    if domain.startswith(("http://", "https://")):
        return domain
    return f"https://{domain}"


new_domain = read_new_domain()
new_url = normalize_url(new_domain) if new_domain else ""

# CSS tùy chỉnh
st.markdown(
    """
    <style>
        .main-title {
            font-size: 2.2rem;
            font-weight: 700;
            color: #1f77b4;
            text-align: center;
            margin-bottom: 0.5rem;
        }
        .subtitle {
            font-size: 1.2rem;
            text-align: center;
            color: #444;
            margin-bottom: 2rem;
        }
        .new-domain-box {
            background: #e8f4fd;
            border: 2px solid #1f77b4;
            border-radius: 12px;
            padding: 1.2rem;
            text-align: center;
            font-size: 1.4rem;
            font-weight: 600;
            color: #0b4f8a;
            margin: 1.5rem 0;
            word-break: break-all;
        }
        .contact-box {
            background: #f7f7f7;
            border-left: 4px solid #1f77b4;
            padding: 1rem;
            border-radius: 6px;
            margin-top: 2rem;
            text-align: center;
        }
        .contact-box a {
            color: #1f77b4;
            font-weight: 600;
            text-decoration: none;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main-title">🔔 Trang web đã đổi tên miền</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Xin lỗi vì sự bất tiện này, chúng tôi đã chuyển sang địa chỉ mới.</div>',
    unsafe_allow_html=True,
)

if new_domain:
    st.markdown(
        f'<div class="new-domain-box">🌐 Tên miền mới: {new_domain}</div>',
        unsafe_allow_html=True,
    )

    # Nút chuyển hướng (mở tab mới)
    st.link_button(
        f"➡️ Chuyển hướng đến {new_domain}",
        new_url,
        use_container_width=True,
        type="primary",
    )

    # Tự động chuyển hướng bằng JS sau 3 giây
    st.markdown(
        f"""
        <script>
            setTimeout(function() {{
                window.open("{new_url}", "_blank");
            }}, 3000);
        </script>
        """,
        unsafe_allow_html=True,
    )
    st.caption("Bạn sẽ được tự động chuyển hướng sau vài giây (nếu trình duyệt cho phép).")
else:
    st.warning(
        "⚠️ Chưa có thông tin tên miền mới. Vui lòng liên hệ quản trị viên."
    )

# Thông tin liên hệ
st.markdown(
    f"""
    <div class="contact-box">
        📧 Liên hệ hỗ trợ: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <hr style="margin-top:2rem;">
    <p style="text-align:center;color:#888;font-size:0.85rem;">
        Cảm ơn bạn đã ghé thăm. Hẹn gặp lại tại địa chỉ mới!
    </p>
    """,
    unsafe_allow_html=True,
)
