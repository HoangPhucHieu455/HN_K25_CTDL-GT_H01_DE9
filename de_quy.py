"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_lieu(ds_lieu):
    """Tổng số liều trong list ds_lieu, tính bằng đệ quy.
    Ví dụ: tong_lieu([2, 3, 1]) trả 6; tong_lieu([]) trả 0."""
    # HOAN_THIEN
    if len(ds_lieu) == 0:
        return 0
    return ds_lieu[0] + tong_lieu(ds_lieu[1:])
   

def la_doi_xung(ma):
    """Mã quà tặng đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("VXV") trả True; la_doi_xung("VX") trả False."""
    # SUA_LOI
    if len(ma) == 0:
        return True
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
