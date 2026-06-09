def tinh_trang_sla(chenhlech):
    if chenhlech < 0:
        return "Hoàn hảo"
    elif chenhlech == 0:
        return "Đạt chuẩn"
    elif chenhlech < 20:
        return "Cảnh báo"
    else:
        return "Nghiêm trọng"

def hien_thi(ds):
    if not ds:
        print("Danh sách trống.")
        return
    print("{:<8}{:<30}{:<20}{:<15}{:<15}{:<10}{:<15}".format("Mã TK","Nội dung","Khách hàng","Cam kết","Thực tế","Lệch","Trạng thái"))
    for t in ds:
        print("{:<8}{:<30}{:<20}{:<15}{:<15}{:<10}{:<15}".format(t["ma"],t["noidung"],t["khachhang"],t["camket"],t["thucte"],t["chenhlech"],t["sla"]))

def them_moi(ds):
    ma=input("Nhập mã TK: ").strip()
    if not ma:
        print("Mã không được rỗng.")
        return
    for t in ds:
        if t["ma"]==ma:
            print("Mã bị trùng ")
            return
    nd=input("Nội dung sự cố: ").strip()
    kh=input("Tên khách hàng: ").strip().title()
    if not nd or not kh:
        print("Không được để trống.")
        return
    try:
        cam=int(input("Thời gian cam kết (phút): "))
        thuc=int(input("Thời gian thực tế (phút): "))
        if cam<=0 or thuc<=0:
            print("Thời gian không hợp lệ.")
            return
    except:
        print("Phải nhập số nguyên.")
        return
    ch=thuc-cam
    sla=tinh_trang_sla(ch)
    ds.append({"ma":ma,"noidung":nd,"khachhang":kh,"camket":cam,"thucte":thuc,"chenhlech":ch,"sla":sla})
    print("Đã thêm thành công.")

def cap_nhat(ds):
    ma=input("Nhập mã TK cần cập nhật: ").strip()
    for t in ds:
        if t["ma"]==ma:
            nd=input("Nội dung mới: ").strip()
            kh=input("Tên khách hàng: ").strip().title()
            try:
                cam=int(input("Thời gian cam kết: "))
                thuc=int(input("Thời gian thực tế: "))
            except:
                print("Phải nhập số.")
                return
            t["noidung"]=nd
            t["khachhang"]=kh
            t["camket"]=cam
            t["thucte"]=thuc
            t["chenhlech"]=thuc-cam
            t["sla"]=tinh_trang_sla(t["chenhlech"])
            print("Đã cập nhật.")
            return
    print("Không tìm thấy mã.")

def xoa(ds):
    ma=input("Nhập mã TK cần xóa: ").strip()
    for t in ds:
        if t["ma"]==ma:
            xn=input("Bạn có chắc muốn xóa vé hỗ trợ này không? (Y/N): ").strip().upper()
            if xn=="Y":
                ds.remove(t)
                print("Đã xóa.")
            else:
                print("Hủy thao tác.")
            return
    print("Không tìm thấy mã.")

def tim_kiem(ds):
    ch=input("Tìm theo (1.Mã / 2.Tên): ").strip()
    if ch=="1":
        ma=input("Nhập mã TK: ").strip()
        kq=[t for t in ds if t["ma"]==ma]
    elif ch=="2":
        ten=input("Nhập tên khách hàng: ").strip().lower()
        kq=[ t for t in ds if ten in t["khachhang"].lower()]
    else:
        print("Lựa chọn sai.")
        return
    if kq:
        hien_thi(kq)
    else:
        print("Không tìm thấy.")

def thong_ke(ds):
    dem={"Hoàn hảo":0,"Đạt chuẩn":0,"Cảnh báo":0,"Nghiêm trọng":0}
    for t in ds:
        dem[t["sla"]]+=1
    print("Thống kê SLA:")
    for k,v in dem.items():
        print(k,":",v)

ds_ticket=[]
while True:
    print("\n--- MENU ---")
    print("1. Hiển thị danh sách")
    print("2. Thêm ticket mới")
    print("3. Cập nhật tiến độ")
    print("4. Xóa ticket")
    print("5. Tìm kiếm yêu cầu")
    print("6. Thống kê SLA")
    print("8. Thoát")
    ch=input("Chọn chức năng: ").strip()
    if ch=="1":
        hien_thi(ds_ticket)
    elif ch=="2":
        them_moi(ds_ticket)
    elif ch=="3":
        cap_nhat(ds_ticket)
    elif ch=="4":
        xoa(ds_ticket)
    elif ch=="5":
        tim_kiem(ds_ticket)
    elif ch=="6":
        thong_ke(ds_ticket)
    elif ch=="8":
        print("Cảm ơn bạn đã sử dụng chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ")
