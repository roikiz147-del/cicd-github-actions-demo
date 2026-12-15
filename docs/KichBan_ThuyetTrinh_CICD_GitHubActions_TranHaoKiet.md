# Kịch bản thuyết trình Đề tài 10: Luồng CI/CD qua GitHub Actions với Vercel và GitHub Pages

- **Học phần:** Điện toán đám mây `COMP1313` — Đề tài 10
- **Giảng viên hướng dẫn:** ThS. Âu Bửu Long
- **Sinh viên thực hiện:** Trần Hào Kiệt — MSSV: `49.01.104.077`
- **Hệ thống thực nghiệm:** `v1.2.0` — commit `71b57d9` trên nhánh `main`
- **Slide đi kèm:** `docs/ThuyetTrinh_CICD_GitHubActions_TranHaoKiet.pptx`
- **Tổng thời lượng:** 15 phút — gồm 10 phút trình bày slide và 4–5 phút demo trực tiếp

---

## 1. Chuẩn bị trước khi trình bày

- Mở PowerPoint ở chế độ **Presenter View** để đọc Speaker Notes trên màn hình cá nhân trong khi máy chiếu chỉ hiển thị slide.
- Mở sẵn một cửa sổ trình duyệt với 4 tab theo đúng thứ tự sau:
  1. Vercel live: `https://cicd-github-actions-demo.vercel.app/`
  2. GitHub Pages live: `https://roikiz147-del.github.io/cicd-github-actions-demo/`
  3. GitHub Actions tab: `https://github.com/roikiz147-del/cicd-github-actions-demo/actions`
  4. Pull Request #1 Red -> Green: `https://github.com/roikiz147-del/cicd-github-actions-demo/pulls?q=is%3Apr`
- Nếu dự kiến thực hiện Live Push ở cuối phần demo, mở sẵn terminal tại thư mục `C:\Users\Aqua\.gemini\antigravity\scratch\cicd-github-actions-demo` và chạy `git status` để kiểm tra nhánh `main` đang sạch.
- **Dự phòng mất mạng:** Sử dụng trực tiếp ảnh chụp màn hình và các Run ID đã gắn sẵn trên Slide 6, Slide 7 và Slide 9 để trình bày mà không phụ thuộc vào trình duyệt.

---

## 2. Kịch bản chi tiết từng Slide

### Slide 1: Trang bìa — 0.5 phút
- **Thao tác:** Đứng ổn định, nhìn lớp và giảng viên.
- **Nội dung truyền đạt:** Giới thiệu bản thân, tên đề tài, bố cục bài trình bày và mục tiêu thực nghiệm chi phí \$0.
- **Nói:** Kính chào Thầy và các bạn. Em là Trần Hào Kiệt, MSSV 49.01.104.077. Hôm nay em xin trình bày Đề tài 10 của học phần Điện toán đám mây: Tìm hiểu luồng CI/CD thông qua GitHub Actions với Vercel và GitHub Pages. Bài trình bày của em gồm 2 phần: khoảng 10 phút nói về kiến trúc, giải phẫu file YAML và kết quả thực nghiệm, sau đó là 4 đến 5 phút demo trực tiếp trên hệ thống v1.2.0 đang chạy thực tế với chi phí 0 đồng.

### Slide 2: Bài toán & Khái niệm CI/CD — 1 phút
- **Thao tác:** Chỉ cột trái Trước đây, rồi quét sang cột phải Giải pháp và 3 khối khái niệm bên dưới.
- **Nội dung truyền đạt:** Nêu 3 rủi ro của quy trình deploy thủ công và định nghĩa gọn 3 khái niệm CI, CD, Zero-touch Deploy.
- **Nói:** Trước khi đi vào cấu hình, em xin nêu bài toán thực tế. Khi triển khai theo cách thủ công, lập trình viên tự build trên máy cá nhân rồi upload lên server qua SSH hoặc giao diện web. Cách này rất dễ bị lệch môi trường, tức là chạy được ở máy mình nhưng lỗi trên server, và dễ quên chạy test khiến lỗi lọt thẳng ra bản công khai. Để giải quyết, CI/CD chia thành 3 bước cốt lõi: CI hay Continuous Integration sẽ tự động chạy lint, test và build mỗi khi có Pull Request để chặn lỗi sớm; CD hay Continuous Deployment sẽ tự động phát hành bản dựng mới lên Public Cloud ngay khi code sạch được merge vào nhánh `main`; còn Zero-touch Deploy nghĩa là toàn bộ quá trình từ Git đến live URL không cần thao tác tay hay SSH, mọi log đều lưu vết minh bạch trên GitHub.

### Slide 3: Kiến trúc tổng thể CI/CD — 1.5 phút
- **Thao tác:** Chỉ theo chiều từ trái sang phải trên Hình 1, khớp với 4 bước 01–04 bên phải.
- **Nội dung truyền đạt:** Giải thích dòng chảy dữ liệu qua 4 tầng từ máy dev đến 2 Public Cloud và lý do chọn cặp GitHub Pages + Vercel.
- **Nói:** Trên slide là sơ đồ kiến trúc tổng thể gồm 4 tầng nối tiếp nhau. Ở tầng 1, lập trình viên viết mã nguồn Node.js trên máy cá nhân và quản lý bằng Git. Khi đẩy code lên tầng 2 là kho lưu trữ GitHub, hệ thống sẽ tiếp nhận Pull Request, quản lý nhánh `main` và lưu các Secrets cần thiết. Tầng 3 là GitHub Actions, nơi cấp các máy ảo `ubuntu-latest` sạch để tự động chạy workflow CI khi có Pull Request và workflow CD khi merge vào `main`. Cuối cùng ở tầng 4, hệ thống phát hành song song lên 2 đích Public Cloud miễn phí: GitHub Pages phục vụ giao diện Static tốc độ cao, còn Vercel chạy Serverless Node.js để xử lý các API động như `/health` và `/api/sum`.

### Slide 4: Giải phẫu file YAML GitHub Actions — 1.5 phút
- **Thao tác:** Chỉ vào khung code nền đen bên trái khi nhắc từng từ khóa tương ứng bên phải.
- **Nội dung truyền đạt:** Phân tích 6 thành phần chính trong file YAML thực tế của repo để đáp ứng yêu cầu nghiên cứu cú pháp GitHub Actions.
- **Nói:** Để làm rõ cách GitHub Actions vận hành, bên trái là trích đoạn file YAML thực tế trong repo và bên phải là 6 thành phần cốt lõi. Thứ nhất, `name` và `on` dùng để đặt tên hiển thị và khai báo sự kiện kích hoạt là `pull_request` hoặc `push` vào `main`. Thứ hai, `permissions` áp dụng nguyên tắc phân quyền tối thiểu, ví dụ workflow CI chỉ được cấp quyền đọc mã nguồn `contents: read`. Thứ ba, `concurrency` bật `cancel-in-progress: true` để tự hủy lượt chạy cũ nếu push nhiều commit liên tiếp trên cùng nhánh. Thứ tư, `jobs` và `runs-on` khai báo công việc chạy trên máy ảo `ubuntu-latest` hoàn toàn sạch. Thứ năm, trong `steps`, từ khóa `uses` gọi các action đóng gói sẵn như `checkout@v4` hay `setup-node@v4`, còn `run` chạy trực tiếp lệnh shell như `npm ci`, `npm run lint` và `npm test`. Thứ sáu, trong workflow CD, `needs` ép job deploy chỉ chạy khi job verify đã pass, còn `secrets` nạp `VERCEL_TOKEN` an toàn mà không ghi trực tiếp vào mã nguồn.

### Slide 5: Cấu trúc dự án & 3 Workflows — 1 phút
- **Thao tác:** Chỉ 3 hộp workflow phía trên, sau đó chỉ Hình 2 bên dưới và khối Shared Renderer `src/dashboard.js` bên phải.
- **Nội dung truyền đạt:** Giải thích lý do tách 3 file workflow độc lập và kiến trúc Shared Renderer `src/dashboard.js` của bản v1.2.0.
- **Nói:** Thay vì dồn tất cả vào một file YAML lớn khó bảo trì, em tách thành 3 workflow riêng biệt: `ci.yml` đóng vai trò cổng kiểm soát chất lượng, còn `cd-pages.yml` và `cd-vercel.yml` cùng lắng nghe nhánh `main` để chạy song song. Như Hình 2 bên dưới, việc tách hai luồng CD độc lập giúp đảm bảo nếu một nền tảng cloud gặp sự cố thì nền tảng còn lại vẫn triển khai bình thường. Về mặt mã nguồn bản v1.2.0, cả Vercel và GitHub Pages dùng chung một bộ giao diện tại `src/dashboard.js`. Riêng `src/app.js` trên Vercel bật header CORS `Access-Control-Allow-Origin: *` để trang tĩnh trên GitHub Pages cũng có thể gọi kiểm thử trực tiếp API trên Vercel.

### Slide 6: Cổng kiểm soát CI: Kịch bản Red -> Green — 1.5 phút
- **Thao tác:** Chỉ timeline 1 -> 2 -> 3 ở trên cùng, sau đó chỉ ảnh FAIL bên trái rồi ảnh PASS bên phải.
- **Nội dung truyền đạt:** Chứng minh cổng CI thực sự chặn được code lỗi logic trên Pull Request #1 trước khi cho phép merge.
- **Nói:** Để chứng minh cổng CI thực sự có tác dụng bảo vệ nhánh chính, em thực hiện kịch bản Red to Green trên Pull Request số 1. Đầu tiên, em tạo commit `550d187` cố ý sửa sai logic hàm cộng `sum`. Ngay lập tức, Run `49450094930` báo đỏ sau 16 giây: bước kiểm tra cú pháp `npm run lint` vẫn qua, nhưng đến bước `Run automated tests` thì dừng ngay với exit code 1, chặn không cho merge code lỗi vào `main`. Tiếp theo, em sửa lại đúng logic và push commit `3e8423f` vào cùng Pull Request đó. Run `49450213930` tự chạy lại trong 15 giây, đạt 4 trên 4 test cases và đóng gói thành công `dist-artifact`. Lúc này Pull Request mới chuyển sang trạng thái xanh và sẵn sàng merge.

### Slide 7: Triển khai Zero-touch lên 2 Public Cloud — 1.5 phút
- **Thao tác:** Chỉ cột trái GitHub Pages, cột phải Vercel, rồi chốt ở khung kết luận phía dưới.
- **Nội dung truyền đạt:** Trình bày bằng chứng thực tế sau khi merge bản v1.2.0 vào `main`, so sánh tốc độ và cơ chế xác thực của 2 cloud.
- **Nói:** Ngay sau khi merge commit `71b57d9` của bản v1.2.0 vào nhánh `main`, hai workflow CD tự động kích hoạt song song. Bên trái là GitHub Pages tại Run `49458889439`, hoàn tất trong 28 giây gồm 14 giây build và 14 giây deploy; luồng này dùng cơ chế OIDC token ngắn hạn nên không cần lưu API key tĩnh. Bên phải là Vercel tại Run `49458889482`, chạy job verify mất 14 giây rồi deploy Serverless Function mất 35 giây, tổng cộng 49 giây và xác thực qua `VERCEL_TOKEN` trong GitHub Secrets. Như vậy chỉ từ một thao tác merge duy nhất, bản v1.2.0 đã có mặt trên cả 2 Public Cloud trong chưa đầy 50 giây mà không cần bất kỳ thao tác thủ công nào.

### Slide 8: Kết quả thực nghiệm v1.2.0 & Bảo mật — 1 phút
- **Thao tác:** Lướt nhanh 4 thẻ KPI, bảng so sánh ở giữa và nhấn mạnh 3 ô Bảo mật dưới cùng.
- **Nội dung truyền đạt:** Chốt các chỉ số đo được của hệ thống v1.2.0, bảng đối chiếu 2 nền tảng và 3 nguyên tắc bảo mật áp dụng.
- **Nói:** Slide này tổng hợp kết quả thực nghiệm của bản v1.2.0. Hệ thống vận hành với chi phí 0 đồng, đạt 4 trên 4 automated tests trước mọi lần phát hành, thời gian phản hồi từ 15 đến 49 giây trên 2 đích Public Cloud. Qua bảng đối chiếu có thể thấy GitHub Pages lợi thế về tốc độ phát hành Static Hosting trong 28 giây và xác thực OIDC gọn nhẹ, còn Vercel mất 49 giây nhưng cung cấp môi trường Serverless Node.js chạy được API thật. Về an toàn hệ thống, em áp dụng đồng thời 3 lớp: phân quyền tối thiểu `permissions`, mã hóa `VERCEL_TOKEN` tại GitHub Secrets, và sử dụng OIDC token tự hết hạn theo từng lượt chạy.

### Slide 9: Kịch bản Demo trực tiếp — 4 đến 5 phút
- **Thao tác:** Chiếu Slide 9 để giới thiệu 4 bước, sau đó nhấn `Alt + Tab` sang cửa sổ trình duyệt đã chuẩn bị sẵn.
  - Bước 1: Mở Tab 1 Vercel và Tab 2 GitHub Pages để đối chiếu giao diện `v1.2.0` và dữ liệu từ GitHub API.
  - Bước 2: Tại khung Smoke Test `/api/sum`, bấm lần lượt 3 nút preset `2 + 3`, `15 + 27`, và `Lỗi 400 (abc + 3)`.
  - Bước 3: Chuyển sang Tab 3 GitHub Actions, mở Run đỏ `49450094930` và Run xanh `49458889482` để chỉ rõ log thực tế.
  - Bước 4 nếu còn dư thời gian và mạng ổn định: chuyển sang terminal PowerShell, chạy lệnh empty commit rồi F5 Tab 3 GitHub Actions cho lớp quan sát pipeline chạy trực tiếp:
    ```powershell
    git commit --allow-empty -m "demo: live trigger CI/CD"
    git push origin main
    ```
- **Nội dung truyền đạt:** Dẫn dắt người xem qua 3–4 thao tác kiểm chứng trực tiếp trên web live và tab GitHub Actions.
- **Nói:** Bây giờ em xin chuyển sang trình duyệt để demo trực tiếp hệ thống v1.2.0 đang chạy thực tế.
  - Đầu tiên, em mở song song 2 trang live trên Vercel và GitHub Pages. Thầy và các bạn có thể thấy giao diện hiển thị phiên bản v1.2.0, trạng thái kết nối và bảng lịch sử các lượt chạy workflow kéo trực tiếp từ GitHub API. Dù GitHub Pages chỉ là trang tĩnh, giao diện vẫn đồng nhất vì dùng chung `src/dashboard.js`.
  - Tiếp theo, em kiểm thử trực tiếp Serverless API tại mục Smoke Test `/api/sum` bằng 3 nút preset. Bấm `2 + 3`, server trả về HTTP 200 OK với kết quả `sum = 5`. Bấm `15 + 27`, kết quả trả về `42`. Bấm trường hợp lỗi `abc + 3`, API lập tức trả về HTTP 400 Bad Request kèm thông báo lỗi JSON, chứng minh backend có kiểm tra dữ liệu đầu vào.
  - Bước thứ ba, em mở tab GitHub Actions trên repository để đối chiếu log thực tế: đây là Run đỏ `49450094930` của PR #1 bị chặn ở bước test, còn đây là Run xanh `49458889482` của bản v1.2.0 cho thấy job `verify` 14 giây chạy xong mới đến job `deploy-vercel` 35 giây.
  - Nếu còn thời gian và mạng ổn định, em sẽ push một empty commit lên nhánh `main` để Thầy và các bạn quan sát 3 workflow tự động kích hoạt và chạy xanh ngay tại lớp.

### Slide 10: Tổng kết & Hỏi đáp — 0.5 phút
- **Thao tác:** Nhấn `Alt + Tab` quay lại PowerPoint, chuyển sang Slide 10.
- **Nội dung truyền đạt:** Khẳng định lại kết quả đã hoàn thành, nhìn nhận thẳng hạn chế và hướng mở rộng, rồi mở phần Q&A.
- **Nói:** Tổng kết lại, đề tài đã hoàn thành đầy đủ sơ đồ kiến trúc, phân tích cấu trúc YAML và xây dựng thành công luồng CI/CD zero-touch chạy thực tế trên 2 Public Cloud với chi phí 0 đồng, có kiểm chứng rõ ràng từ kịch bản Red to Green đến live API. Hạn chế hiện tại là hệ thống chưa tách môi trường staging, chưa có cơ chế tự động rollback khi healthcheck thất bại và chưa đóng gói bằng Docker; đây sẽ là hướng phát triển tiếp theo cho các dự án lớn hơn. Em xin cảm ơn Thầy và các bạn đã lắng nghe, em rất mong nhận được câu hỏi và góp ý ạ.

---

## 3. Trả lời nhanh Q&A

1. **Đề tài ghi AWS/Azure, sao em làm GitHub Pages và Vercel?**
   Khi thực hiện, tài khoản AWS free tier bị giữ xác minh nhiều ngày và Azure từ chối free account yêu cầu pay-as-you-go. Em chuyển sang GitHub Pages và Vercel để giữ nguyên quy tắc \$0 cho sinh viên mà vẫn chứng minh đủ 100% kiến trúc CI/CD, phân quyền OIDC/Secrets và tách biệt Static với Serverless trên Public Cloud.

2. **Khác nhau giữa `uses` và `run` trong YAML?**
   `uses` gọi một Action đóng gói sẵn từ GitHub Marketplace như `actions/checkout@v4`; `run` thực thi trực tiếp lệnh shell hoặc CLI trên runner như `npm ci` hay `npm test`.

3. **Vì sao GitHub Pages không cần Secret còn Vercel lại cần `VERCEL_TOKEN`?**
   GitHub Pages tích hợp native OIDC với GitHub Actions nên cấp token ngắn hạn tự hết hạn qua `id-token: write`. Vercel CLI là nền tảng bên thứ ba nên cần `VERCEL_TOKEN` lưu dạng Encrypted Secret trên GitHub.

4. **Nếu có người cố tình đẩy code lỗi thì sao?**
   Với Pull Request, `ci.yml` chạy test và báo đỏ ngay để chặn merge. Kể cả khi push thẳng lên `main`, `cd-vercel.yml` vẫn có job `verify` đứng trước `deploy-vercel` qua từ khóa `needs: verify`, nên nếu test fail thì bước deploy tự hủy, không ghi đè bản lỗi lên production.

5. **Vì sao dùng `npm ci` thay vì `npm install` trong CI?**
   `npm ci` cài chính xác đúng phiên bản đã khóa trong `package-lock.json`, chạy nhanh hơn và báo lỗi ngay nếu lockfile không khớp, tránh lệch môi trường giữa máy dev và runner.

---

## 4. Nhắc bảo mật sau khi bảo vệ xong

- Vào Vercel Dashboard thu hồi `VERCEL_TOKEN` cũ từng dùng trong phiên chat và tạo token mới cập nhật lại vào GitHub Secrets của repository `roikiz147-del/cicd-github-actions-demo`.
