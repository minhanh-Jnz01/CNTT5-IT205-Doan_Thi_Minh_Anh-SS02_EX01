
# Khi thực hiện test case 135 luồng chương trình chạy if đầu tiên ra Yellow
# Nhưng theo đúng thì phải print ra red cho thấy chương trình bị sai logic dù
# không lỗi cú pháp.
# Do khối lệnh if else chạy từ trên xuống dưới nên vấn đề đặt điều kiện vô cùng 
# quan trọng, phải hiểu rõ logic chương trình để không bị lỗi logic chương trình

# code fix
print('---EMERGENCY TRIAGE SYSTEM---')
heart_rate = int(input("Enter patient's heart rate (bpm):  "))

if heart_rate > 120:
    print('Priority: Red - Critical condition! Immedition action required.')
elif heart_rate > 100:
    print('Priority: Yellow - Abnormal. monitor closely.')
elif heart_rate < 60:
    print('Priority: Blue - Bradycardia. Require ultrasound.')
else: 
    print('Priority: Green - Stable. Please wait in the lobby. ')

print('Triage process completed.')
