import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="📚", layout="wide")

# Dữ liệu mẫu: thay bằng dữ liệu thật nếu giảng viên yêu cầu.
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà",
               "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 9.0, 7.5, 8.5, 7.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Giua_ky":    [7.5, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuoi_ky":    [8.0, 8.5, 7.0, 9.0, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5]
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.subheader("1. Bảng điểm của sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

st.subheader("2. Thống kê kết quả")
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
c2.metric("Điểm cao nhất", f'{cao_nhat["Tong_ket"]:.2f}')
c3.metric("Điểm thấp nhất", f'{thap_nhat["Tong_ket"]:.2f}')
c4.metric("Số sinh viên đạt", f"{so_dat}/10")

st.write(f'**Sinh viên có điểm cao nhất:** {cao_nhat["Ho_ten"]} ({cao_nhat["Tong_ket"]:.2f})')
st.write(f'**Sinh viên có điểm thấp nhất:** {thap_nhat["Ho_ten"]} ({thap_nhat["Tong_ket"]:.2f})')

st.subheader("3. Tra cứu điểm theo sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_chon].iloc[0]
st.write(f"**Họ tên:** {sv['Ho_ten']}")
a, b, c, d, e = st.columns(5)
a.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
b.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
d.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
e.metric("Xếp loại", sv["Xep_loai"])

st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.4)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.markdown("---")
st.caption("Người tạo ứng dụng: Trần Nguyễn Bảo Long | MSSV: 044208009738")
