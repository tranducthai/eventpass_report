from dio import *
M = MONO
d = Diagram("Hình 4.1", 900, 320)
d.v("c", "<b>Controller</b> – REST (" + M % "/..." + ") và nội bộ (" + M % "/internal/..." + "), Guard xác thực, DTO kiểm tra dữ liệu vào", SVC, 20, 10, 860, 56)
d.v("s", "<b>Service</b> – logic nghiệp vụ, chuyển trạng thái, giao dịch cơ sở dữ liệu", SVC, 120, 120, 660, 56)
d.v("p", "<b>Prisma client</b><br>cơ sở dữ liệu riêng", BOX, 20, 230, 260, 70)
d.v("h", "<b>Service client</b><br>gọi HTTP nội bộ tới dịch vụ khác", BOX, 320, 230, 260, 70)
d.v("r", "<b>RabbitMQ service</b><br>phát / nhận thông điệp", BOX, 620, 230, 260, 70)
d.e("c", "s")
d.e("s", "p", "", ORTH, exit=(0.15, 1), entry=(0.5, 0))
d.e("s", "h")
d.e("s", "r", "", ORTH, exit=(0.85, 1), entry=(0.5, 0))
d.save("hinh-4-1.drawio")
