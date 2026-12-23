import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 10.0],
    'Giữa kỳ': [7.5, 8.0, 6.0, 9.0, 7.0, 5.0, 8.5, 6.5, 7.5, 9.0],
    'Cuối kỳ': [7.8, 8.2, 6.5, 9.2, 7.2, 5.8, 8.6, 7.0, 7.8, 9.2]
}
df = pd.DataFrame(data)
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

st.subheader("Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_sv_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)}")
with col2:
    st.metric("Cao nhất", f"{sv_max['Họ tên']} ({sv_max['Tổng kết']})")
    st.metric("Thấp nhất", f"{sv_min['Họ tên']} ({sv_min['Tổng kết']})")

st.subheader("Tra cứu điểm sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df['Họ tên'].tolist())
sv = df[df['Họ tên'] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv['Chuyên cần'])
c2.metric("Giữa kỳ", sv['Giữa kỳ'])
c3.metric("Cuối kỳ", sv['Cuối kỳ'])
c4.metric("Tổng kết", sv['Tổng kết'])
c5.metric("Xếp loại", sv['Xếp loại'])

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df['Họ tên'], df['Tổng kết'], color='#4A90E2')
ax.invert_yaxis()
ax.set_title('Điểm tổng kết của 10 sinh viên', fontsize=13, fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Sinh viên')
ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.6)
for i, v in enumerate(df['Tổng kết']):
    ax.text(v + 0.1, i, f'{v:.2f}', va='center')
st.pyplot(fig)

st.markdown("---")
st.caption("Người tạo ứng dụng: Nguyễn Yến Nhi - MSSV: 31")
