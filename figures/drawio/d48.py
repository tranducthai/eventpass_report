from dio import *
M = MONO
d = Diagram("Hình 4.8", 1100, 1000)
d.v("pg", "Cổng thanh toán<br>SePay / PayPal", CLOUD, 20, 10, 220, 110)
d.v("grp", "Hệ thống EventPass – mỗi dịch vụ một exchange dạng topic", GROUP, 10, 170, 1080, 680)
# hàng 1
d.v("pay", "<b>payment-service</b><br>máy trạng thái chỉ tiến", SVC, 30, 300, 200, 70)
d.v("q1", M % "payment.events" + "<br>" + M % "PaymentSucceeded", DB, 290, 290, 200, 90)
d.v("bk", "<b>booking-service</b><br>chủ sở hữu đơn hàng", SVC, 550, 300, 200, 70)
d.v("q2", M % "booking.events" + "<br>" + M % "OrderPaid", DB, 830, 290, 200, 90)
d.v("ev", "<b>event-service</b>", SVC, 550, 215, 200, 44)
# hàng 2
d.v("noti", "<b>notification-service</b><br>email + Socket.IO", SVC, 30, 560, 200, 70)
d.v("q3", M % "ticket.events" + "<br>" + M % "TicketIssued", DB, 290, 550, 200, 90)
d.v("tk", "<b>ticket-service</b><br>phát vé, ký QR Ed25519", SVC, 550, 560, 200, 70)
d.v("dlq", "DLQ (thư chết)", DB, 570, 720, 160, 80)
d.v("brevo", "Brevo<br>(email vé)", CLOUD, 40, 880, 180, 100)
# ghi chú
d.v("n1", "<b>Đối soát:</b> mỗi 2 phút hỏi lại cổng các khoản " + M % "PENDING" + " quá lâu.", NOTE, 30, 410, 200, 90)
d.v("n2", "Mỗi bên nhận ghi " + M % "eventId" + " vào " + M % "ProcessedEvent" + " trong cùng giao dịch với tác dụng phụ.", NOTE, 290, 690, 220, 100)
d.v("n3", "<b>Ví dụ " + M % "OrderPaid" + ":</b><br>{ eventId: \"7f3c-...\",<br>&nbsp;&nbsp;occurredAt: \"2026-...\",<br>&nbsp;&nbsp;payload: { orderId, userId, eventId,<br>&nbsp;&nbsp;&nbsp;&nbsp;items: [ { orderItemId,<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seatId | ticketTypeId } ] } }", NOTE + "fontSize=13;", 800, 640, 270, 150)
# luồng
d.e("pg", "pay", "webhook / IPN", ORTH, exit=(0.5, 1), entry=(0.5, 0))
d.e("pay", "q1", "①", ORTH)
d.e("q1", "bk", "②", ORTH)
d.e("bk", "q2", "③", ORTH)
d.e("bk", "ev", "HTTP: xác nhận ghế đã bán", ORTH)
d.e("q2", "tk", "④ phát hành vé", ORTH, exit=(0.5, 1), entry=(1, 0.5), pts=[(930, 595)])
d.e("tk", "q3", "⑤", ORTH)
d.e("q3", "noti", "", ORTH)
d.e("q3", "bk", "đơn → " + M % "TICKET_ISSUED", ORTH, exit=(0.5, 0), entry=(0.5, 1), pts=[(390, 470), (650, 470)])
d.e("tk", "dlq", "lỗi ⇒ nack", ORTH + DASH)
d.e("noti", "brevo", "", ORTH, exit=(0.5, 1), entry=(0.5, 0))
d.save("hinh-4-8.drawio")
