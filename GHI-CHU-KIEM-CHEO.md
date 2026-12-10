# Ghi chú kiểm chéo — The Funniest One-Line Excuse for Being Late

## Đề bài

Chương trình ghi đúng 1 dòng, tối đa 120 ký tự, vào `/output/entry.txt`.
Kèo: `u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010`, $2,
0 phí, đóng 13/12 07:05 VN.
Link kèo: https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010

## Câu chốt (dùng nguyên văn từng byte)

> I ran for the bus, dropped my sandwich, and watched a pigeon board with it while the driver shut the doors on me.

- Số ký tự Nâu đã đếm (Python, không tính newline cuối): **113**
- ASCII thuần, 1 dòng duy nhất.
- Dự phòng (chỉ dùng nếu câu chốt trượt tự kiểm): #4 — 101 ký tự;
  #3 — 104 ký tự.

## Cách tự kiểm

1. Chạy 2 lần vào 2 thư mục test khác nhau:
   `MAKEFUN_OUTPUT_DIR=/tmp/funniest-excuse-20261210-test python3 main.py`
2. So 2 file ra giống hệt từng byte (`cmp`), sha256 khớp câu chốt,
   độ dài đúng 113 byte.
3. Grep toàn bộ cây repo (kể cả `.git`) với danh sách cấm ở
   `~/.ssh/makefun-chuoi-cam.txt` — phải 0 hit.

## Lưu ý quan trọng

- `main.py` ghi file **KHÔNG thêm newline cuối** (`write_bytes`, không
  `print`).
- `entry.txt` trong repo cũng **không có newline cuối** (113 byte đúng).
- `main.py` tự đọc lại file đã ghi và kiểm sha256 trước khi thoát 0;
  lỗi kiểm tra thì exit 1 và không ghi file.
