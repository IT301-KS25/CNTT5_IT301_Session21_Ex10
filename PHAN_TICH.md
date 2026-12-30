Phân tích và thiết kế: ghép hai phòng vừa đúng ngân sách cho đoàn
1. Input / Output
Hàm	Đầu vào (kiểu dữ liệu)	Trả về khi hợp lệ	Trả về trong các bẫy
sort_rooms	rooms: list các tuple (str, int)	List mới xếp theo (giá, mã phòng)	Rỗng: []. Cùng giá: mã nhỏ đứng trước. rooms giữ nguyên
find_pair	sorted_rooms: list đã xếp; budget: int	((lo, hi), số bước)	Rỗng hoặc một phòng: (None, 0). Không có cặp: (None, số bước), nhiều nhất n - 1 bước
pair_rooms	rooms: list chưa xếp; budget: int	Chuỗi có hai phòng và số bước	Chuỗi "không ghép được, k bước"; hết phòng thì k = 0
pair_many	rooms: list chưa xếp; budgets: list int	List chuỗi theo thứ tự ngân sách	budgets rỗng: []. Hết phòng: mỗi dòng "không ghép được, 0 bước"
2. Giải thuật find_pair và lưu đồ
B1: đặt lo = 0, hi = n - 1, steps = 0.
B2: nếu lo >= hi thì trả (None, steps).
B3: tăng steps, tính total = giá ở lo + giá ở hi.
B4: nếu total == budget thì trả ((lo, hi), steps).
B5: nếu total > budget thì giảm hi, ngược lại tăng lo. Quay lại B2.
Sai
Đúng
Đúng
Sai
Đúng
Sai
Bắt đầu
lo = 0, hi = n - 1, steps = 0
lo < hi?
Trả None, steps
steps tăng 1, tính total
total == budget?
Trả lo, hi và steps
total > budget?
hi giảm 1
lo tăng 1
3. Chạy tay ngân sách 1310

Sau khi xếp:

Vị trí	0	1	2	3	4	5	6
Mã	P102	P305	P204	P101	P407	P306	P203
Giá	450	520	610	700	780	890	950
Bước	lo	hi	Tổng	So với ngân sách	Dịch
1	0	6	450 + 950 = 1400	Lớn hơn	hi = 5
2	0	5	450 + 890 = 1340	Lớn hơn	hi = 4
3	0	4	450 + 780 = 1230	Nhỏ hơn	lo = 1
4	1	4	520 + 780 = 1300	Nhỏ hơn	lo = 2
5	2	4	610 + 780 = 1390	Lớn hơn	hi = 3
6	2	3	610 + 700 = 1310	Bằng	Trả ((2, 3), 6)
4. Vì sao bỏ được một đầu; ví dụ chưa xếp cho kết quả sai

Khi tổng lớn hơn ngân sách:

Phòng ở lo là phòng rẻ nhất còn lại. Câu này cần dữ liệu đã xếp.
Vậy phòng đắt nhất ghép với bất kỳ phòng nào khác cũng có tổng lớn hơn hoặc bằng tổng hiện tại.
Tổng hiện tại đã vượt ngân sách, nên phòng đắt nhất không thể thuộc cặp nào. Bỏ nó đi (hi -= 1).

Ví dụ chưa xếp: [("A", 500), ("B", 900), ("C", 400)], ngân sách 1400.

Bước 1: 500 + 400 = 900, nhỏ hơn, lo = 1. Phòng A bị loại.
Bước 2: 900 + 400 = 1300, nhỏ hơn, lo = 2. Dừng.

Gọi thẳng find_pair trả (None, 2), trong khi A + B = 1400. Phòng 500 không phải rẻ nhất (400 mới là rẻ nhất) nên loại nó là sai.

5. Bộ dữ liệu thử

S là 7 phòng trong kịch bản chạy thử.

Bẫy	Đầu vào	Kết quả mong đợi	Kết quả chạy thật
1. Chưa xếp	A 500, B 900, C 400; ngân sách 1400	A + B, 2 bước	A (500) + B (900), 2 bước
2. Giữ list gốc	pair_many(S, ...) rồi in rooms[0]	('P101', 700)	('P101', 700)
3. Một phòng	P501 700; ngân sách 1400	Không ghép được, 0 bước	Không ghép được, 0 bước
3. Cùng giá	P502 700, P501 700; ngân sách 1400	P501 + P502, 1 bước	P501 (700) + P502 (700), 1 bước
4. Không có cặp	S; ngân sách 2000	Không ghép được, 6 bước	Không ghép được, 6 bước
4. Hết phòng	[]; ngân sách 1400	Không ghép được, 0 bước	Không ghép được, 0 bước
5. Dữ liệu lớn	20000 phòng, 100 ngân sách không khớp	100 dòng, xếp 1 lần, dưới 2 giây	100 dòng, xếp 1 lần, khoảng 0,36 giây
6. Độ phức tạp

n là số phòng, q là số ngân sách.

Cách làm	Thời gian	n = 20000, q = 100 (ước lượng)
Xếp một lần rồi hai con trỏ	O(n log n + q·n)	khoảng 2,3 triệu
Xếp lại trong từng yêu cầu	O(q·n log n)	khoảng 30 triệu
Vét cạn mọi cặp	O(q·n²)	khoảng 20 tỷ

Bộ nhớ phụ: O(n) cho bản sao đã xếp (chưa tính q dòng kết quả), không cần thêm từ điển cho từng yêu cầu.