# Báo cáo ĐATN: Xây dựng hệ thống bán vé sự kiện trực tuyến (EventPass)

## Lấy PDF

Mỗi lần đẩy lên nhánh `main`, GitHub Actions tự biên dịch. Vào tab **Actions**, mở lần chạy mới nhất và tải `bao-cao-datn` ở mục **Artifacts**.

## Biên dịch trên máy

Cần TeX Live có XeLaTeX.

```bash
latexmk -xelatex main.tex
```

## Dùng trên Overleaf

Tải mã nguồn về dạng .zip, vào Overleaf chọn **New Project > Upload Project**, rồi đặt **Compiler** là **XeLaTeX**.

## Cấu trúc

| Đường dẫn | Nội dung |
| --- | --- |
| `main.tex` | Tên đề tài, tác giả, thứ tự các phần |
| `preamble.tex` | Phông, lề, tiêu đề, bảng, mã nguồn |
| `chapters/` | Bìa, lời cảm ơn, các chương, tài liệu tham khảo, phụ lục |
| `figures/` | Hình vẽ và ảnh chụp giao diện |

Chữ đỏ, viết bằng `\can{...}`, là chỗ còn cần bổ sung. Số hình, bảng và mục được đánh tự động.
