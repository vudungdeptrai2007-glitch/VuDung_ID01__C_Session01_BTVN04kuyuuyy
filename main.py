
# TEST CASE PHÁT HIỆN LỖI API

# STT: 1
# Dữ liệu/Endpoint gửi lên:
#   PUT /orders/999/status
#   Body:
#   {
#       "status": "SHIPPING"
#   }
#
# Kết quả hiện tại:
#   HTTP Status: 200 OK
#   Body:
#   {
#       "statusCode": 200,
#       "message": "Cập nhật thành công",
#       "data": null
#   }
#
# Kết quả đúng mong muốn:
#   HTTP Status: 404 Not Found
#   Body:
#   {
#       "detail": "Order not found"
#   }
#
# Lỗi phát hiện:
#   - API không dừng khi không tìm thấy đơn hàng.
#   - Chỉ dùng print() nên vẫn tiếp tục thực thi.
#   - Trả về 200 OK thay vì 404 Not Found.


# STT: 2
# Dữ liệu/Endpoint gửi lên:
#   PUT /orders/1/status
#   Body:
#   {
#       "status": "TRONG_SANG"
#   }
#
# Kết quả hiện tại:
#   HTTP Status: 200 OK
#   Body:
#   {
#       "error": "Trạng thái không hợp lệ"
#   }
#
# Kết quả đúng mong muốn:
#   HTTP Status: 400 Bad Request
#   Body:
#   {
#       "detail": "Trạng thái không hợp lệ"
#   }
#
# Lỗi phát hiện:
#   - API trả về sai mã HTTP.
#   - Trạng thái không hợp lệ phải bị chặn bằng lỗi HTTP 400 Bad Request,
#     không phải trả về 200 OK kèm thông báo lỗi.