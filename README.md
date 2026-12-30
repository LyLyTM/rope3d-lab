# rope3d-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
"From In-Distribution to Out-of-Distribution: Rethinking Inference and
RoPE in World-Action Models" (arXiv:2612.45950, Jiahao Li, Tinghe Ding,
He Wang, nộp 29/12/2026). Chỉ đọc abstract chính thức nên không chạy
mô hình world-action nào; lab kiểm tra ba tỉ lệ thành công in ra tự
hàm ý điều gì, phần định tính nào không có số, và minh họa đồ chơi vì
sao RoPE cùng cơ sở quay mới giữ tính tương đối vị trí.

## Abstract nói gì

Mô hình world-action ghép dự đoán hình ảnh với sinh hành động qua
attention video–hành động hỗn hợp. So ba paradigm điều kiện
huấn luyện–suy luận (action-only, joint denoising/Joint, inverse
dynamics/IDM): truy cập token tương lai nhiễu hoặc đã khử nhiễu cải
thiện độ bền OOD hơn chỉ điều kiện quan sát. Che khớp (matched
masking) và phá giá trị tương lai bằng nhiễu Gaussian làm mọi biến thể
biết tương lai "sụp đổ" (collapse) khi truy cập tương lai bị chặn hoặc
thay bằng nhiễu, trong khi bỏ truy cập quan sát trực tiếp "phần lớn
giữ nguyên" hiệu năng. RoPE 1D cho hành động và 3D cho video không
đảm bảo tính đẳng biến vị trí tương đối xuyên modal, nên tác giả đề
xuất 3D Action RoPE trong cùng cơ sở quay; căn chỉnh đúng thì thắng
RoPE 1D ở cả Joint và IDM, đạt tỉ lệ thành công "lên tới" (up to)
99,0% LIBERO, 70,6% LIBERO-Plus, 92,3% RoboTwin 2.0. Abstract không in
tỉ lệ của RoPE 1D, số episode/task, điểm từng paradigm, mức "sụp đổ"
hay "phần lớn giữ nguyên" bằng số, cỡ mô hình, hay biến thể căn chỉnh
nào cho con số "lên tới".

## Phát hiện

- **Khoảng cách điểm che tỉ lệ hỏng**: LIBERO 99,0% vs LIBERO-Plus
  70,6% cách 28,4 điểm, nhưng tỉ lệ hỏng 1,0% vs 29,4% gấp đúng
  147/5 = 29,4x; RoboTwin 2.0 92,3% cách LIBERO-Plus 21,7 điểm với
  hỏng gấp 42/11 ≈ 3,82x. Odds thành công: 99, 353/147 ≈ 2,40,
  923/77 ≈ 11,99. Trung bình ba tỉ lệ đúng 87,3%, trung vị 92,3% —
  nhưng ba benchmark khác nhau, trung bình không có nghĩa vận hành.
- **"Up to" là cực đại trên biến thể, không phải điểm điển hình**:
  3D Action RoPE thắng 1D ở cả hai paradigm biết tương lai (Joint,
  IDM), nên mỗi con số in ra là max trên ít nhất hai cấu hình, có thể
  thêm biến thể căn chỉnh ("properly aligned"). Abstract không in
  điểm của cấu hình còn lại hay của RoPE 1D, nên gain thật nằm đâu đó
  trong (0, 99,0] điểm ở LIBERO — không tách được đóng góp của RoPE
  khỏi chọn cấu hình tốt nhất.
- **Trần LIBERO gần như đóng**: trên 99,0% chỉ còn 1,0 điểm dư địa,
  nên mọi cải tiến sau ở LIBERO bị chặn ở 1,0 điểm bất kể phương
  pháp; LIBERO-Plus còn 29,4 điểm — đó mới là nơi phân biệt được
  phương pháp, và cũng là nơi tỉ lệ thấp nhất.
- **Không mẫu số thì không biết độ chắc**: in 99,0% cần tối thiểu 96
  episode (95/96), 70,6% hợp với chỉ 12/17, 92,3% hợp với 12/13.
  Đồ chơi sai số chuẩn nhị thức: ở n=100, LIBERO-Plus ±4,56 điểm,
  RoboTwin ±2,67; ở n=1.000 còn ±1,44/±0,84. Abstract không in n nên
  không biết con số nào trong hai chế độ này.
- **Bằng chứng phụ thuộc tương lai hoàn toàn định tính**: factorial
  truy cập tương lai (có/không) × quan sát trực tiếp (có/không) có
  4 ô, abstract gắn số cho 0 ô — "collapse" và "largely preserves"
  không có tỉ lệ thành công, nên không tính được mức phụ thuộc, và
  không rõ "sụp đổ" là về 0%, về mức action-only, hay thấp hơn cả hai.
- **Đồ chơi RoPE**: logit attention quay 2D chỉ phụ thuộc hiệu vị trí
  khi tần số hai phía bằng nhau (cùng cơ sở): dịch cả hai vị trí +1
  giữ nguyên logit (sai số 0); tần số lệch 1,0 vs 0,5 làm logit đổi
  tối đa ~0,483 trên các offset thử — đó là cơ chế abstract mô tả,
  nhưng abstract không in tần số/cách căn chỉnh trục 3D cụ thể.

## Chạy

```bash
python3 -m unittest test_rope3d_lab -v
python3 benchmark.py
```

Thư viện chuẩn thuần, số học Fraction chính xác, không phụ thuộc ngoài.

## English summary

Exact-Fraction audit of the 3D Action RoPE abstract
(arXiv:2612.45950). Success rates "up to" 99.0% LIBERO, 70.6%
LIBERO-Plus, 92.3% RoboTwin 2.0 hide failure ratios of 29.4x and
3.82x; "up to" is a max over at least the Joint and IDM variants with
no 1D-RoPE baseline printed, so the gain is unidentified; LIBERO has
only 1.0 point of headroom left; no episode counts are printed (99.0%
needs n>=96, 70.6% fits 12/17); the future-token collapse / observation
removal factorial (4 cells) carries zero numbers; a toy rotary logit
shows shared-basis equivariance (error 0) vs heterogeneous frequencies
(error ~0.483). Abstract only; no model was run.
