<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>VAT 7% Calculator</title>
    <style>
        * { box-sizing: border-box; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
        body { background-color: #f4f7f6; display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; }
        .card { background: white; padding: 30px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); width: 100%; max-width: 380px; }
        h2 { text-align: center; color: #333; margin-top: 0; }
        .form-group { margin-bottom: 20px; }
        label { display: block; margin-bottom: 8px; color: #666; font-size: 14px; }
        input { width: 100%; padding: 12px; border: 1px solid #ccc; border-radius: 6px; font-size: 16px; outline: none; }
        input:focus { border-color: #007bff; }
        button { width: 100%; padding: 12px; background-color: #007bff; color: white; border: none; border-radius: 6px; font-size: 16px; font-weight: bold; cursor: pointer; transition: background 0.2s; }
        button:hover { background-color: #0056b3; }
        .result-box { margin-top: 25px; padding: 15px; background: #eef5ff; border-radius: 6px; border-left: 4px solid #007bff; }
        .result-item { display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 15px; }
        .result-item.total { font-weight: bold; font-size: 18px; color: #007bff; margin-top: 10px; border-top: 1px solid #ddd; padding-top: 8px; }
    </style>
</head>
<body>

    <div class="card">
        <h2>คำนวณภาษี VAT 7%</h2>
        <div class="form-group">
            <label for="price">ราคาสินค้าก่อน VAT (บาท)</label>
            <input type="number" id="price" placeholder="0.00" min="0" step="any">
        </div>
        <button onclick="calculateVAT()">คำนวณภาษี</button>

        <div class="result-box">
            <div class="result-item">
                <span>ภาษี VAT (7%):</span>
                <span id="vatText">0.00</span>
            </div>
            <div class="result-item total">
                <span>ราคารวมทั้งสิ้น:</span>
                <span id="totalText">0.00</span>
            </div>
        </div>
    </div>

    <script>
        function calculateVAT() {
            const priceInput = document.getElementById('price').value;
            const price = parseFloat(priceInput);

            if (isNaN(price) || price < 0) {
                alert('กรุณากรอกจำนวนเงินให้ถูกต้อง');
                return;
            }

            const vat = price * 0.07;
            const total = price + vat;

            document.getElementById('vatText').innerText = vat.toLocaleString('th-TH', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' บาท';
            document.getElementById('totalText').innerText = total.toLocaleString('th-TH', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' บาท';
        }
    </script>

</body>
</html>
