# HTML FORM -- TỔNG HỢP THẺ VÀ THUỘC TÍNH

Tài liệu ôn tập HTML Form: các thẻ, thuộc tính, kiểu `input`, kiểm tra
dữ liệu và ví dụ tổng hợp.

## 1. Các thẻ HTML liên quan đến Form

  Thẻ            Chức năng
  -------------- ---------------------------------------------
  `<form>`       Tạo biểu mẫu nhập và gửi dữ liệu
  `<input>`      Tạo trường nhập dữ liệu
  `<label>`      Tạo nhãn mô tả cho trường nhập
  `<textarea>`   Nhập văn bản nhiều dòng
  `<select>`     Tạo danh sách lựa chọn
  `<option>`     Tạo một lựa chọn trong `select`
  `<optgroup>`   Nhóm các lựa chọn trong `select`
  `<button>`     Tạo nút bấm
  `<fieldset>`   Nhóm các trường liên quan trong form
  `<legend>`     Đặt tiêu đề cho nhóm `fieldset`
  `<datalist>`   Cung cấp danh sách gợi ý cho `input`
  `<output>`     Hiển thị kết quả tính toán
  `<progress>`   Hiển thị tiến trình hoàn thành
  `<meter>`      Hiển thị giá trị trong một phạm vi xác định

## 2. Thuộc tính của `<form>`

  ---------------------------------------------------------------------------------
  Thuộc tính              Chức năng               Ví dụ
  ----------------------- ----------------------- ---------------------------------
  `action`                Địa chỉ nhận dữ liệu    `action="/submit"`
                          khi gửi form            

  `method`                Phương thức gửi dữ liệu `method="post"`

  `enctype`               Kiểu mã hóa dữ liệu khi `enctype="multipart/form-data"`
                          gửi                     

  `target`                Nơi hiển thị kết quả    `target="_blank"`
                          sau khi gửi             

  `autocomplete`          Bật/tắt tự động điền dữ `autocomplete="on"`
                          liệu                    

  `novalidate`            Bỏ qua kiểm tra hợp lệ  `novalidate`
                          khi gửi form            

  `name`                  Đặt tên cho form        `name="register"`

  `accept-charset`        Xác định bảng mã ký tự  `accept-charset="UTF-8"`
                          gửi đi                  
  ---------------------------------------------------------------------------------

### 2.1. Các giá trị của `method`

  Giá trị   Chức năng
  --------- ------------------------------------------
  `get`     Gửi dữ liệu qua URL (query string)
  `post`    Gửi dữ liệu trong phần thân HTTP request

**Phân biệt GET và POST**

  GET                                  POST
  ------------------------------------ ----------------------------------------
  Dữ liệu thường xuất hiện trên URL    Dữ liệu nằm trong request body
  Phù hợp truy vấn, tìm kiếm           Phù hợp gửi dữ liệu, tạo hoặc cập nhật
  URL có thể lưu vào bookmark          Dữ liệu form không nằm trong URL
  Không phù hợp gửi dữ liệu nhạy cảm   Không tự đảm bảo bảo mật

> POST không đồng nghĩa với mã hóa hay bảo mật. Muốn bảo vệ dữ liệu khi
> truyền cần sử dụng HTTPS.

## 3. Thuộc tính của `<input>`

### 3.1. Thuộc tính chung

  -----------------------------------------------------------------------
  Thuộc tính                          Chức năng
  ----------------------------------- -----------------------------------
  `type`                              Xác định loại trường nhập

  `id`                                Định danh phần tử

  `name`                              Tên trường dữ liệu được gửi lên
                                      server

  `value`                             Giá trị của trường nhập

  `placeholder`                       Nội dung gợi ý khi chưa nhập

  `required`                          Bắt buộc nhập

  `disabled`                          Vô hiệu hóa trường nhập; thường
                                      không gửi dữ liệu lên server

  `readonly`                          Chỉ đọc, không cho chỉnh sửa; vẫn
                                      có thể được gửi lên server

  `autofocus`                         Tự động đặt focus khi trang tải

  `autocomplete`                      Bật/tắt gợi ý tự động điền

  `form`                              Liên kết input với form thông qua
                                      ID

  `list`                              Liên kết với danh sách gợi ý
                                      `datalist`

  `title`                             Cung cấp thông tin bổ sung

  `multiple`                          Cho phép chọn nhiều giá trị hoặc
                                      tệp ở các type hỗ trợ

  `checked`                           Đánh dấu sẵn checkbox hoặc radio
  -----------------------------------------------------------------------

### 3.2. Thuộc tính kiểm tra dữ liệu (Validation)

  Thuộc tính    Chức năng                       Ví dụ
  ------------- ------------------------------- -----------------------
  `required`    Không được để trống             `required`
  `minlength`   Độ dài tối thiểu                `minlength="6"`
  `maxlength`   Độ dài tối đa                   `maxlength="20"`
  `min`         Giá trị nhỏ nhất                `min="1"`
  `max`         Giá trị lớn nhất                `max="100"`
  `step`        Bước tăng/giảm hợp lệ           `step="0.5"`
  `pattern`     Kiểm tra định dạng bằng RegEx   `pattern="[0-9]{10}"`

**Lưu ý về `pattern`:** Thuộc tính này dùng biểu thức chính quy để kiểm
tra giá trị. Nó không tự sửa dữ liệu sai; trình duyệt sẽ chặn gửi form
nếu giá trị không hợp lệ. `pattern` chỉ kiểm tra khi trường có giá trị;
kết hợp `required` nếu muốn bắt buộc nhập.

### 3.3. Một số pattern thường gặp

  Pattern              Ý nghĩa
  -------------------- -------------------------------------------
  `[0-9]+`             Một hoặc nhiều chữ số
  `[0-9]{10}`          Đúng 10 chữ số
  `[0-9]{6}`           Đúng 6 chữ số
  `[a-zA-Z]+`          Một hoặc nhiều chữ cái tiếng Anh
  `[a-z]{3,10}`        Từ 3 đến 10 chữ cái thường
  `.{3,10}`            Từ 3 đến 10 ký tự bất kỳ (trừ xuống dòng)
  `[A-Z]{2}[0-9]{4}`   2 chữ in hoa theo sau bởi 4 chữ số

## 4. Các giá trị `type` của `<input>`

HTML có 22 giá trị `type` tiêu chuẩn.

### 4.1. Nhập văn bản

  Type         Chức năng
  ------------ -------------------------------
  `text`       Nhập văn bản thông thường
  `password`   Nhập mật khẩu, ký tự được che
  `email`      Nhập địa chỉ email
  `tel`        Nhập số điện thoại
  `url`        Nhập địa chỉ URL
  `search`     Nhập nội dung tìm kiếm

### 4.2. Nhập số và thời gian

  Type               Chức năng
  ------------------ --------------------------------------
  `number`           Nhập số
  `range`            Thanh trượt chọn giá trị
  `date`             Chọn ngày
  `time`             Chọn giờ
  `datetime-local`   Chọn ngày và giờ theo giờ địa phương
  `month`            Chọn tháng và năm
  `week`             Chọn tuần và năm

### 4.3. Lựa chọn

  Type         Chức năng
  ------------ ----------------------------------------------------
  `checkbox`   Ô tích chọn, cho phép chọn nhiều
  `radio`      Nút chọn; các radio cùng `name` tạo thành một nhóm

### 4.4. Tệp và các trường đặc biệt

  Type       Chức năng
  ---------- -------------------------------
  `file`     Chọn tệp từ thiết bị
  `color`    Chọn màu sắc
  `hidden`   Trường dữ liệu ẩn
  `submit`   Nút gửi form
  `reset`    Nút đặt lại form
  `button`   Nút bấm thông thường
  `image`    Nút gửi form sử dụng hình ảnh

## 5. Thuộc tính của các thẻ Form khác

### 5.1. `<label>`

  Thuộc tính   Chức năng
  ------------ ----------------------------------------------
  `for`        Liên kết label với phần tử có `id` tương ứng

``` html
<label for="email">Email:</label>
<input type="email" id="email" name="email">
```

### 5.2. `<textarea>`

  Thuộc tính      Chức năng
  --------------- ------------------------------------------------
  `name`          Tên trường dữ liệu
  `rows`          Số dòng hiển thị
  `cols`          Chiều rộng hiển thị tính theo số ký tự
  `placeholder`   Nội dung gợi ý
  `maxlength`     Độ dài tối đa
  `minlength`     Độ dài tối thiểu
  `required`      Bắt buộc nhập
  `readonly`      Chỉ đọc
  `disabled`      Vô hiệu hóa
  `wrap`          Quy định cách xử lý xuống dòng khi gửi dữ liệu

### 5.3. `<select>`

  Thuộc tính   Chức năng
  ------------ -------------------------------
  `name`       Tên trường dữ liệu
  `id`         Định danh phần tử
  `multiple`   Cho phép chọn nhiều
  `size`       Số lựa chọn hiển thị cùng lúc
  `required`   Bắt buộc chọn
  `disabled`   Vô hiệu hóa

### 5.4. `<option>`

  Thuộc tính   Chức năng
  ------------ ---------------------------------
  `value`      Giá trị được gửi lên server
  `selected`   Được chọn mặc định
  `disabled`   Không cho chọn
  `label`      Nhãn thay thế nội dung hiển thị

### 5.5. `<optgroup>`

  Thuộc tính   Chức năng
  ------------ ------------------------------
  `label`      Tên nhóm lựa chọn (bắt buộc)
  `disabled`   Vô hiệu hóa toàn bộ nhóm

### 5.6. `<button>`

  Thuộc tính        Chức năng
  ----------------- ------------------------------------------------
  `type="submit"`   Gửi form
  `type="reset"`    Đặt lại form
  `type="button"`   Nút bấm thông thường
  `name`            Tên dữ liệu gửi đi khi nút được dùng để submit
  `value`           Giá trị gửi đi khi nút được dùng để submit
  `disabled`        Vô hiệu hóa nút
  `form`            Liên kết với form thông qua ID
  `formaction`      Ghi đè `action` của form
  `formmethod`      Ghi đè `method` của form

> Trong form, `<button>` mặc định thường có hành vi submit nếu không
> khai báo `type`. Nên ghi rõ `type` để tránh gửi form ngoài ý muốn.

### 5.7. `<fieldset>` và `<legend>`

  Thẻ          Thuộc tính   Chức năng
  ------------ ------------ ----------------------------------
  `fieldset`   `disabled`   Vô hiệu hóa các trường bên trong
  `fieldset`   `form`       Liên kết với form
  `fieldset`   `name`       Đặt tên cho nhóm
  `legend`     ---          Đặt tiêu đề cho fieldset

### 5.8. `<datalist>`

  Thành phần   Thuộc tính   Chức năng
  ------------ ------------ ---------------------------
  `datalist`   `id`         Định danh danh sách gợi ý
  `option`     `value`      Giá trị gợi ý

Ví dụ:

``` html
<label for="browser">Trình duyệt:</label>
<input list="browsers" id="browser" name="browser">

<datalist id="browsers">
    <option value="Chrome">
    <option value="Edge">
    <option value="Firefox">
</datalist>
```

`input` dùng thuộc tính `list` trùng với `id` của `datalist`. Người dùng
vẫn có thể nhập giá trị khác ngoài danh sách gợi ý.

### 5.9. `<output>`

  Thuộc tính   Chức năng
  ------------ -----------------------------------------------------------
  `name`       Tên phần tử output
  `for`        Liệt kê ID các phần tử liên quan, cách nhau bằng dấu cách
  `form`       Liên kết với form

### 5.10. `<progress>` và `<meter>`

  -----------------------------------------------------------------------
  Thẻ                     Thuộc tính thường gặp   Chức năng
  ----------------------- ----------------------- -----------------------
  `progress`              `value`, `max`          Hiển thị tiến trình
                                                  hoàn thành

  `meter`                 `value`, `min`, `max`,  Hiển thị giá trị trong
                          `low`, `high`,          một phạm vi xác định
                          `optimum`               
  -----------------------------------------------------------------------

## 6. Các thuộc tính toàn cục thường gặp

Đây là những thuộc tính có thể sử dụng trên nhiều phần tử HTML, không
riêng Form.

  Thuộc tính          Chức năng
  ------------------- ------------------------------------------
  `id`                Định danh phần tử
  `class`             Phân loại phần tử
  `style`             CSS trực tiếp
  `title`             Thông tin bổ sung
  `hidden`            Ẩn phần tử
  `lang`              Ngôn ngữ nội dung
  `tabindex`          Quy định thứ tự điều hướng bằng phím Tab
  `contenteditable`   Cho phép chỉnh sửa nội dung
  `draggable`         Cho phép kéo thả
  `dir`               Hướng văn bản
  `data-*`            Lưu dữ liệu tùy chỉnh
  `accesskey`         Phím tắt truy cập phần tử

## 7. Ví dụ tổng hợp HTML Form

``` html
<form action="/register" method="post">
    <fieldset>
        <legend>Thông tin cá nhân</legend>

        <label for="name">Họ tên:</label>
        <input type="text" id="name"
               name="name" required>

        <label for="email">Email:</label>
        <input type="email" id="email"
               name="email" required>

        <label for="phone">Số điện thoại:</label>
        <input type="text" id="phone"
               name="phone"
               pattern="[0-9]{10}"
               title="Nhập đúng 10 chữ số"
               required>

        <label for="gender">Giới tính:</label>
        <select id="gender" name="gender">
            <option value="male">Nam</option>
            <option value="female">Nữ</option>
        </select>

        <label for="bio">Giới thiệu:</label>
        <textarea id="bio" name="bio"></textarea>

        <button type="submit">Đăng ký</button>
        <button type="reset">Đặt lại</button>
    </fieldset>
</form>
```

## 8. Checklist ôn tập

-   [ ] Nắm chức năng các thẻ Form.
-   [ ] Phân biệt `action`, `method`, `enctype`, `target`.
-   [ ] Phân biệt GET và POST.
-   [ ] Nắm các thuộc tính chung của `input`.
-   [ ] Phân biệt `required`, `disabled`, `readonly`.
-   [ ] Hiểu `pattern` và các biểu thức RegEx cơ bản.
-   [ ] Thuộc 22 giá trị `input type`.
-   [ ] Phân biệt `checkbox` và `radio`.
-   [ ] Phân biệt `select`, `datalist` và `textarea`.
-   [ ] Hiểu `fieldset` và `legend`.
-   [ ] Phân biệt `progress` và `meter`.

## 9. Mẹo ghi nhớ nhanh

  Câu hỏi               Đáp án
  --------------------- --------------
  Tạo biểu mẫu?         `<form>`
  Tạo ô nhập?           `<input>`
  Tạo nhãn?             `<label>`
  Nhập nhiều dòng?      `<textarea>`
  Danh sách lựa chọn?   `<select>`
  Một lựa chọn?         `<option>`
  Nhóm lựa chọn?        `<optgroup>`
  Nhóm trường?          `<fieldset>`
  Tiêu đề nhóm?         `<legend>`
  Gợi ý nhập liệu?      `<datalist>`
  Hiển thị kết quả?     `<output>`
  Kiểm tra định dạng?   `pattern`
  Bắt buộc nhập?        `required`
  Vô hiệu hóa?          `disabled`
  Chỉ đọc?              `readonly`
  Gửi form?             `submit`
  Đặt lại form?         `reset`

------------------------------------------------------------------------

**Ghi chú:** Đây là tài liệu tổng hợp HTML Form phục vụ ôn tập. Một số
thuộc tính chỉ áp dụng cho những `input type` nhất định; hãy xem đúng
ngữ cảnh khi sử dụng.
