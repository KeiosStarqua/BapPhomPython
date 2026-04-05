# define : 

# python : con trăn
# logic
import ctypes
import time
import platform
import subprocess
import webbrowser
import pyautogui



def press_windows_key():
    """Press the left Windows key to open the Start menu on Windows.

    This uses the Win32 `keybd_event` call via `ctypes`. On non-Windows
    platforms the function is a no-op and prints a short message.
    """
    if platform.system() != "Windows":
        print("press_windows_key() is only supported on Windows.")
        return

    VK_LWIN = 0x5B
    KEYEVENTF_KEYDOWN = 0
    KEYEVENTF_KEYUP = 2
    try:
        ctypes.windll.user32.keybd_event(VK_LWIN, 0, KEYEVENTF_KEYDOWN, 0)
        time.sleep(0.05)
        ctypes.windll.user32.keybd_event(VK_LWIN, 0, KEYEVENTF_KEYUP, 0)
    except Exception as e:
        print("Error pressing Windows key:", e)

# def tron_hoc(student_name):
#     # B1: bảo bạn canh cô
#     bao_ban_canh_co()
#     # B2: canh bác bảo vệ đi ngủ
#     canh_bao_bao_ve_di_ngu()  
#     # B3: treo ra khỏi cổng
#     treo_ra_khoi_cong()

#     if bi_bat():
#         chay_that_nhanh(dich_den= "Nhà")

#         # đá tung cửa nhà
#         da_tung_cua_nha()

#         # chuẩn bị tinh thần ăn chửi
#         chuan_bi_tinh_than_an_chui()

#         # chuẩn bị ăn gậy từ mẫu thân
#         chuan_bi_an_gay_tu_mau_than()

def open_paint():
    """Mở ứng dụng Paint trên Windows."""
    if platform.system() != "Windows":
        print("open_paint() chỉ hỗ trợ trên Windows.")
        return
    subprocess.Popen(["mspaint"])


def open_youtube_search():
    """Mở YouTube trên trình duyệt mặc định và focus vào thanh tìm kiếm."""
    webbrowser.open("https://www.youtube.com")
    time.sleep(3)   # chờ trang tải xong
    pyautogui.press("/")  # phím tắt YouTube: focus ô tìm kiếm
    time.sleep(0.3)
    pyautogui.typewrite("Hoshino Aqua", interval=0.05)
    pyautogui.press("enter")


def main():
    # trốn học 10 lần
    open_youtube_search()
    # for i in range(10):
    #     tron_hoc(student_name= "Bấp")

# Đoạn code đặc biệt
# Dùng để chạy file python này
if __name__ == "__main__":
    main()
